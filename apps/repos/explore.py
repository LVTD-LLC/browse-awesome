"""Discovery helpers for catalog pages: lenses, sparklines, previews and tangents."""

import re
from collections import defaultdict
from dataclasses import dataclass, replace
from datetime import timedelta
from html import unescape
from urllib.parse import quote

import markdown as md
import nh3
from django.core.cache import cache
from django.db import models
from django.db.models import Count, Max
from django.db.models.functions import RowNumber, TruncDate
from django.utils import timezone
from django.utils.html import strip_tags
from django.utils.text import Truncator

from apps.repos.list_mentions import list_mention_count
from apps.repos.models import AwesomeListItem, Repository, RepositorySnapshot

HIDDEN_GEM_MAX_STARS = 3000
HIDDEN_GEM_MIN_STARS = 50
HIDDEN_GEM_ACTIVE_DAYS = 180
HIDDEN_GEM_MIN_LISTS = 2
NEW_REPOSITORY_DAYS = 365
# Many repositories are refreshed less than weekly, so a month rarely holds two captures.
SPARKLINE_DAYS = 90
SPARKLINE_WIDTH = 88
SPARKLINE_HEIGHT = 28
CACHED_LENS_SIZE = 300
CACHED_LENS_TIMEOUT_SECONDS = 10 * 60
README_PREVIEW_MAX_CHARS = 9000
LIST_PREVIEW_REPOSITORIES = 3
LIST_PREVIEW_LANGUAGES = 4
LIST_PREVIEW_TIMEOUT_SECONDS = 10 * 60
RANDOM_POOL_SIZE = 400
RANDOM_POOL_TIMEOUT_SECONDS = 30 * 60


@dataclass(frozen=True)
class Lens:
    key: str
    label: str
    description: str
    params: tuple[tuple[str, str], ...] = ()
    # Metric shown as the headline number on each row while this lens is active.
    headline: str = "stars"
    # Ranking is expensive over the whole catalog, so unfiltered views reuse a cached top list.
    cached: bool = False

    @property
    def sort(self) -> str:
        return dict(self.params).get("sort", "stars")


LENSES = (
    Lens("popular", "Popular", "The most starred repositories across every tracked awesome list."),
    Lens(
        "trending",
        "Trending",
        "Ranked by GitHub stars gained in the last 7 days.",
        (("sort", "stars_growth_7d"),),
        headline="stars_growth_7d",
        cached=True,
    ),
    Lens(
        "gems",
        "Hidden gems",
        f"Under {HIDDEN_GEM_MAX_STARS:,} stars, pushed in the last 6 months, and ranked by how "
        "many curators picked them.",
        (
            ("sort", "gems"),
            ("min_stars", str(HIDDEN_GEM_MIN_STARS)),
            ("max_stars", str(HIDDEN_GEM_MAX_STARS)),
            ("updated_days", str(HIDDEN_GEM_ACTIVE_DAYS)),
            ("archived", "no"),
        ),
    ),
    Lens(
        "new",
        "New",
        "Repositories created on GitHub in the last year, most starred first.",
        (("sort", "stars"), ("created_days", str(NEW_REPOSITORY_DAYS))),
    ),
    Lens(
        "active",
        "Most active",
        "Ranked by commits landed in the last 7 days.",
        (("sort", "commits_growth_7d"),),
        headline="commits_growth_7d",
        cached=True,
    ),
    Lens(
        "curated",
        "Curators' picks",
        "Repositories that appear on the most awesome lists.",
        (("sort", "awesome"),),
        headline="awesome_count",
    ),
)
LENSES_BY_KEY = {lens.key: lens for lens in LENSES}
DEFAULT_LENS = LENSES[0]
# Shown in place of the default lens while a keyword search is active.
BEST_MATCH_LENS = replace(
    DEFAULT_LENS,
    label="Best match",
    description="Best matches for your words first; stars count too.",
)
SORT_HEADLINES = {
    "stars_growth_7d": "stars_growth_7d",
    "commits_growth_7d": "commits_growth_7d",
    "awesome": "awesome_count",
    "least_awesome": "awesome_count",
    "forks": "forks",
    "commits": "commit_count",
}


def resolve_lens(params) -> Lens:
    return LENSES_BY_KEY.get((params.get("view") or "").strip(), DEFAULT_LENS)


def lens_params(params, lens: Lens | None = None):
    """Return query params with the lens presets filled in where the visitor set nothing."""
    lens = lens or resolve_lens(params)
    effective = params.copy()
    explicit_sort = bool((params.get("sort") or "").strip())
    for name, value in lens.params:
        if name == "sort":
            if not explicit_sort:
                effective["sort"] = value
            continue
        if not (params.get(name) or "").strip():
            effective[name] = value
    return effective


def lens_headline(lens: Lens, params) -> str:
    sort = (params.get("sort") or "").strip()
    if sort:
        return SORT_HEADLINES.get(sort, "stars")
    return lens.headline


def lens_is_unrefined(params) -> bool:
    """True when the request only selects a lens (and maybe a page)."""
    return not any(
        (value or "").strip() for name, value in params.items() if name not in {"view", "page"}
    )


def cached_lens_repository_ids(lens: Lens, queryset) -> list[int]:
    key = f"repos:lens:v1:{lens.key}"
    ids = cache.get(key)
    if ids is None:
        ids = list(queryset.values_list("pk", flat=True)[:CACHED_LENS_SIZE])
        cache.set(key, ids, CACHED_LENS_TIMEOUT_SECONDS)
    return ids


def order_by_id_position(queryset, ids: list[int]):
    if not ids:
        return queryset.none()
    position = models.Case(
        *[models.When(pk=pk, then=models.Value(index)) for index, pk in enumerate(ids)],
        output_field=models.IntegerField(),
    )
    return queryset.filter(pk__in=ids).annotate(lens_position=position).order_by("lens_position")


# ---------- Sparklines ----------


def build_sparkline(values: list[int]) -> dict | None:
    if len(values) < 2:
        return None
    low, high = min(values), max(values)
    span = high - low
    step = SPARKLINE_WIDTH / (len(values) - 1)
    pad = 2
    usable = SPARKLINE_HEIGHT - pad * 2
    points = []
    for index, value in enumerate(values):
        x = round(index * step, 1)
        y = (
            round(pad + usable - ((value - low) / span) * usable, 1)
            if span
            else SPARKLINE_HEIGHT / 2
        )
        points.append(f"{x},{y}")
    line = "M" + " L".join(points)
    delta = values[-1] - values[0]
    return {
        "path": line,
        "area": f"{line} L{SPARKLINE_WIDTH},{SPARKLINE_HEIGHT} L0,{SPARKLINE_HEIGHT} Z",
        "trend": "up" if delta > 0 else "down" if delta < 0 else "flat",
        "delta": delta,
        "width": SPARKLINE_WIDTH,
        "height": SPARKLINE_HEIGHT,
    }


def attach_repository_sparklines(repositories, *, days: int = SPARKLINE_DAYS) -> list:
    """Attach a star sparkline to each repository using one grouped query."""
    repository_list = list(repositories)
    repository_ids = [repository.pk for repository in repository_list]
    if not repository_ids:
        return repository_list
    rows = (
        RepositorySnapshot.objects.filter(
            repository_id__in=repository_ids,
            captured_at__gte=timezone.now() - timedelta(days=days),
        )
        .annotate(day=TruncDate("captured_at"))
        .values("repository_id", "day")
        .annotate(day_stars=Max("stars"))
        .order_by("repository_id", "day")
    )
    series = defaultdict(list)
    for row in rows:
        series[row["repository_id"]].append(row["day_stars"])
    for repository in repository_list:
        values = series.get(repository.pk, [])
        if values and values[-1] != repository.stars:
            values.append(repository.stars)
        repository.sparkline = build_sparkline(values)
        repository.sparkline_days = days
    return repository_list


# ---------- Hidden gems and tangents ----------


def is_hidden_gem(repository) -> bool:
    mentions = getattr(repository, "awesome_count", None)
    if mentions is None or mentions < HIDDEN_GEM_MIN_LISTS:
        return False
    if repository.is_archived or not repository.github_pushed_at:
        return False
    if not HIDDEN_GEM_MIN_STARS <= repository.stars <= HIDDEN_GEM_MAX_STARS:
        return False
    return repository.github_pushed_at >= timezone.now() - timedelta(days=HIDDEN_GEM_ACTIVE_DAYS)


def hidden_gem_queryset(queryset):
    return (
        queryset.filter(
            stars__gte=HIDDEN_GEM_MIN_STARS,
            stars__lte=HIDDEN_GEM_MAX_STARS,
            is_archived=False,
            is_disabled=False,
            github_pushed_at__gte=timezone.now() - timedelta(days=HIDDEN_GEM_ACTIVE_DAYS),
        )
        .exclude(description="")
        .annotate(
            awesome_count=list_mention_count(),
        )
        .filter(awesome_count__gte=HIDDEN_GEM_MIN_LISTS)
    )


def random_repository_pool(queryset) -> list[int]:
    """Cache a pool of gem ids so 'Surprise me' never scans the catalog per click."""
    key = "repos:random-pool:v3"
    ids = cache.get(key)
    if ids is None:
        ids = list(
            hidden_gem_queryset(queryset)
            .order_by("-awesome_count", "-stars")
            .values_list("pk", flat=True)[:RANDOM_POOL_SIZE]
        )
        if not ids:
            ids = list(queryset.order_by("-stars").values_list("pk", flat=True)[:RANDOM_POOL_SIZE])
        cache.set(key, ids, RANDOM_POOL_TIMEOUT_SECONDS)
    return ids


def more_from_owner(repository, queryset, *, limit: int = 4):
    return list(
        queryset.filter(owner=repository.owner)
        .exclude(pk=repository.pk)
        .only("owner", "name", "full_name", "description", "language", "stars")
        .order_by("-stars", "full_name")[:limit]
    )


def catalog_facets(filter_options: dict) -> dict:
    return {
        "languages": (filter_options.get("language_counts") or [])[:12],
        "topics": (filter_options.get("topic_options") or [])[:14],
    }


def repository_language_counts(queryset, *, limit: int = 14) -> list[dict]:
    return [
        {"name": row["language"], "count": row["count"]}
        for row in queryset.exclude(language="")
        .values("language")
        .annotate(count=Count("id"))
        .order_by("-count", "language")[:limit]
    ]


def language_mix(language_counts, total: int, *, limit: int = 6) -> list[dict]:
    """Shares for a stacked language bar; the remainder is folded into 'Other'."""
    rows = [
        {"name": row.get("language") or row.get("name"), "count": row["count"]}
        for row in language_counts
    ]
    if not rows or not total:
        return []
    shown = rows[:limit]
    mix = [
        {**row, "percent": round(row["count"] * 100 / total, 1)}
        for row in shown
        if row["count"] * 100 / total >= 1
    ]
    other = total - sum(row["count"] for row in mix)
    if other > 0 and mix:
        mix.append({"name": "", "count": other, "percent": round(other * 100 / total, 1)})
    return mix


def _list_previews(list_ids: list[int], visible_repositories) -> dict[int, dict]:
    ranked_items = (
        AwesomeListItem.objects.filter(
            awesome_list_id__in=list_ids,
            repository__in=visible_repositories,
        )
        .annotate(
            list_rank=models.Window(
                expression=RowNumber(),
                partition_by=[models.F("awesome_list_id")],
                order_by=[models.F("repository__stars").desc(), models.F("repository_id").asc()],
            )
        )
        .filter(list_rank__lte=LIST_PREVIEW_REPOSITORIES)
        .values_list(
            "awesome_list_id",
            "repository__owner",
            "repository__name",
            "repository__stars",
        )
        .order_by("awesome_list_id", "list_rank")
    )
    repositories = defaultdict(list)
    for list_id, owner, name, stars in ranked_items:
        repositories[list_id].append({"owner": owner, "name": name, "stars": stars})

    language_rows = (
        AwesomeListItem.objects.filter(
            awesome_list_id__in=list_ids,
            repository__in=visible_repositories,
        )
        .exclude(repository__language="")
        .values("awesome_list_id", "repository__language")
        .annotate(count=Count("id"))
        .order_by("awesome_list_id", "-count", "repository__language")
    )
    languages = defaultdict(list)
    for row in language_rows:
        languages[row["awesome_list_id"]].append(
            {"name": row["repository__language"], "count": row["count"]}
        )

    previews = {}
    for list_id in list_ids:
        rows = languages.get(list_id, [])
        previews[list_id] = {
            "repositories": repositories.get(list_id, []),
            "languages": language_mix(
                rows,
                sum(row["count"] for row in rows),
                limit=LIST_PREVIEW_LANGUAGES,
            ),
        }
    return previews


def attach_list_previews(awesome_lists, visible_repositories) -> list:
    """Attach top repositories and a language mix to each list, cached per list."""
    list_page = list(awesome_lists)
    keys = {
        awesome_list.pk: f"repos:list-preview:v1:{awesome_list.pk}" for awesome_list in list_page
    }
    cached = cache.get_many(keys.values())
    previews = {pk: cached[key] for pk, key in keys.items() if key in cached}
    missing = [pk for pk in keys if pk not in previews]
    if missing:
        computed = _list_previews(missing, visible_repositories)
        cache.set_many(
            {keys[pk]: preview for pk, preview in computed.items()},
            LIST_PREVIEW_TIMEOUT_SECONDS,
        )
        previews.update(computed)
    for awesome_list in list_page:
        preview = previews.get(awesome_list.pk, {})
        awesome_list.preview_repositories = preview.get("repositories", [])
        awesome_list.preview_languages = preview.get("languages", [])
    return list_page


# ---------- README and update previews ----------

README_TAGS = {
    "a",
    "blockquote",
    "br",
    "code",
    "em",
    "h1",
    "h2",
    "h3",
    "h4",
    "hr",
    "li",
    "ol",
    "p",
    "pre",
    "strong",
    "table",
    "tbody",
    "td",
    "th",
    "thead",
    "tr",
    "ul",
}
README_URL_SCHEMES = {"http", "https", "mailto"}
_EMPTY_BLOCK_RE = re.compile(r"<(a|p|h[1-4]|li|em|strong)(\s[^>]*)?>(\s|<br\s*/?>|&nbsp;)*</\1>")


def _readme_link_filter(repository: Repository):
    base = repository.url.rstrip("/")
    branch = quote(repository.default_branch or "HEAD", safe="/")

    def filter_attribute(tag: str, attr: str, value: str) -> str | None:
        if tag != "a" or attr != "href":
            return value
        href = value.strip()
        if href.startswith("#"):
            return f"{base}{href}"
        if href.lower().startswith(("http://", "https://", "mailto:")):
            return href
        if href.startswith("//"):
            return f"https:{href}"
        # Anything else is treated as a path inside the repository, never as a scheme.
        return f"{base}/blob/{branch}/{quote(href.lstrip('./'), safe='/#?=&%')}"

    return filter_attribute


def render_readme_preview(repository: Repository) -> str:
    """Render the start of a stored README as sanitized HTML without images."""
    text = (repository.readme or "").strip()
    if not text or (repository.readme_path or "").lower().endswith(".rst"):
        return ""
    if len(text) > README_PREVIEW_MAX_CHARS:
        text = text[:README_PREVIEW_MAX_CHARS].rsplit("\n", 1)[0]
    rendered = md.Markdown(extensions=["fenced_code", "tables"]).convert(text)
    html = nh3.clean(
        rendered,
        tags=README_TAGS,
        clean_content_tags={"script", "style", "picture", "svg"},
        attributes={"a": {"href"}},
        attribute_filter=_readme_link_filter(repository),
        url_schemes=README_URL_SCHEMES,
        link_rel="nofollow noopener noreferrer",
    )
    # Badge rows collapse to empty links and paragraphs once images are removed.
    for _ in range(3):
        html = _EMPTY_BLOCK_RE.sub("", html)
    return html.strip() if strip_tags(html).strip() else ""


def html_excerpt(html: str, *, chars: int = 220) -> str:
    text = " ".join(unescape(strip_tags((html or "").replace("<", " <"))).split())
    return Truncator(text).chars(chars)


def attach_issue_excerpts(issues, *, chars: int = 220) -> list:
    issue_list = list(issues)
    for issue in issue_list:
        issue.excerpt = html_excerpt(issue.content_html, chars=chars)
    return issue_list
