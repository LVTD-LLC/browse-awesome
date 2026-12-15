from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import date, datetime, time
from pathlib import Path
from urllib.parse import urlsplit

import yaml
from django.conf import settings
from django.templatetags.static import static
from django.urls import reverse
from django.utils import timezone
from django.utils.dateparse import parse_date, parse_datetime
from django.utils.html import strip_tags

from apps.blog.markdown import render_blog_markdown

# Retired blog slugs that permanently redirect to an evergreen /best/ page.
LEGACY_BLOG_TO_BEST_SLUGS = {
    # First-generation November 2026 slugs.
    "ai-agent-github-repos-november-2026": "open-source-ai-agents",
    "most-active-ai-agent-repos-november-2026": "open-source-ai-coding-agents",
    "hidden-gem-ai-agent-repos-november-2026": "underrated-open-source-ai-agents",
    "new-ai-agent-repos-november-2026": "new-open-source-ai-agents",
    # Keyword slugs used before the move to evergreen /best/ pages.
    "trending-open-source-ai-agents-november-2026": "open-source-ai-agents",
    "open-source-ai-coding-agents-november-2026": "open-source-ai-coding-agents",
    "underrated-open-source-ai-agents-november-2026": "underrated-open-source-ai-agents",
    "new-open-source-ai-agents-november-2026": "new-open-source-ai-agents",
    "trending-open-source-ai-tools-november-2026": "open-source-ai-tools",
    "local-llm-tools-november-2026": "local-llm-tools",
    "open-source-elevenlabs-alternatives-november-2026": "open-source-elevenlabs-alternatives",
    "underrated-open-source-ai-tools-november-2026": "underrated-open-source-ai-tools",
    "new-open-source-ai-tools-november-2026": "new-open-source-ai-tools",
}
# /guides/ is the single index for both /best/ pages and /blog/ how-tos.
GUIDES_TITLE = "Guides to open-source projects on GitHub | Browse Awesome"
GUIDES_DESCRIPTION = (
    "Monthly-updated picks of the best open-source projects on GitHub, plus how-tos for "
    "finding and vetting repositories yourself."
)
GUIDES_INTRO = (
    "Ranked picks of open-source projects, updated every month from our star and commit "
    "snapshots, plus how-tos for finding and checking repositories yourself."
)
GUIDES_BEST_HEADING = "Best open-source projects, updated monthly"
GUIDES_BEST_INTRO = (
    "What's worth installing in each category, ranked by real GitHub activity. We read every "
    "project before listing it, and each guide gets fresh data every month."
)
GUIDES_HOWTO_HEADING = "Find and vet repositories yourself"
GUIDES_HOWTO_INTRO = (
    "The methods behind our lists: searching awesome lists, filtering by license or framework, "
    "reading star growth correctly, and testing a shortlist before you commit to one."
)
# Section labels that are not topics, and friendlier chip labels for how-to topics.
GUIDE_SECTION_CATEGORIES = frozenset({"Best of"})
GUIDE_TOPIC_LABELS = {
    "Repository discovery": "Finding repos",
    "Repository evaluation": "Evaluating repos",
}
BLOG_DEFAULT_AUTHOR = "Rasul Kireev"
BLOG_PUBLISHER_NAME = "LVTD LLC"
BLOG_SLUG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]*$")
BLOG_REQUIRED_FRONTMATTER = ("title", "description", "published_at")


class BlogPostNotFound(Exception):
    pass


class BlogPostValidationError(ValueError):
    pass


@dataclass(frozen=True)
class BlogPost:
    slug: str
    title: str
    description: str
    content: str
    html: str
    published_at: datetime
    updated_at: datetime
    author: str
    author_type: str
    seo_title: str
    meta_description: str
    keywords: tuple[str, ...]
    categories: tuple[str, ...]
    tags: tuple[str, ...]
    canonical_url: str
    image: str
    image_alt: str
    robots: str
    reading_time_minutes: int
    source_path: Path
    faq: tuple[tuple[str, str], ...] = ()
    featured_repositories: tuple[str, ...] = ()
    section: str = "blog"
    edition: str = ""

    @property
    def is_best_page(self) -> bool:
        return self.section == "best"

    def get_absolute_url(self):
        return section_detail_url(self.section, self.slug)

    @property
    def image_url(self) -> str:
        # Content validation also runs before collectstatic has built the manifest.
        return build_absolute_public_url(self.image) if self.image else default_blog_image_url()

    @property
    def display_title(self) -> str:
        return self.seo_title or self.title

    @property
    def seo_description(self) -> str:
        return self.meta_description or self.description

    @property
    def topic(self) -> str:
        """First category that names a subject rather than a section, as a chip label."""
        for category in self.categories:
            if category not in GUIDE_SECTION_CATEGORIES:
                return GUIDE_TOPIC_LABELS.get(category, category)
        return ""

    @property
    def metadata_keywords(self) -> tuple[str, ...]:
        return self.keywords or (*self.categories, *self.tags)


def get_blog_posts_dir() -> Path:
    return Path(getattr(settings, "BLOG_POSTS_DIR", settings.BASE_DIR / "apps" / "blog" / "posts"))


def get_best_pages_dir() -> Path:
    return Path(getattr(settings, "BEST_PAGES_DIR", settings.BASE_DIR / "apps" / "blog" / "best"))


def section_detail_url(section: str, slug: str) -> str:
    if section == "best":
        return reverse("best:page_detail", kwargs={"slug": slug})
    return reverse("blog:post_detail", kwargs={"slug": slug})


def _section_dir(section: str) -> Path:
    return get_best_pages_dir() if section == "best" else get_blog_posts_dir()


def build_absolute_public_url(path: str) -> str:
    parsed = urlsplit(path)
    if parsed.scheme in {"http", "https"}:
        return path
    return f"{settings.SITE_URL.rstrip('/')}/{path.lstrip('/')}"


def default_blog_image_url() -> str:
    return build_absolute_public_url(static("brand/awesome-repos-social.png"))


def is_blog_slug(value: str) -> bool:
    return bool(BLOG_SLUG_PATTERN.fullmatch(value))


def _coerce_string(value) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _ensure_aware_datetime(value: datetime) -> datetime:
    if timezone.is_naive(value):
        return timezone.make_aware(value, timezone.get_default_timezone())
    return value


def _coerce_datetime(value, field_name: str, source_path: Path) -> datetime:
    if isinstance(value, datetime):
        return _ensure_aware_datetime(value)
    if isinstance(value, date):
        return _ensure_aware_datetime(datetime.combine(value, time.min))
    if isinstance(value, str):
        parsed_datetime = parse_datetime(value)
        if parsed_datetime:
            return _ensure_aware_datetime(parsed_datetime)
        parsed_date = parse_date(value)
        if parsed_date:
            return _ensure_aware_datetime(datetime.combine(parsed_date, time.min))
    raise BlogPostValidationError(
        f"{source_path}: frontmatter field '{field_name}' must be a date or datetime."
    )


def _coerce_list(value) -> tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        values = value.split(",")
    elif isinstance(value, list | tuple | set):
        values = value
    else:
        values = [value]
    return tuple(item for item in (_coerce_string(item) for item in values) if item)


GITHUB_REPOSITORY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def _coerce_faq(value, source_path: Path) -> tuple[tuple[str, str], ...]:
    if value is None:
        return ()
    if not isinstance(value, list):
        raise BlogPostValidationError(f"{source_path}: faq must be a list.")
    entries = []
    for item in value:
        question = _coerce_string(item.get("question")) if isinstance(item, dict) else ""
        answer = _coerce_string(item.get("answer")) if isinstance(item, dict) else ""
        if not question or not answer:
            raise BlogPostValidationError(
                f"{source_path}: each faq entry needs a question and an answer."
            )
        entries.append((question, answer))
    return tuple(entries)


def _coerce_repositories(value, source_path: Path) -> tuple[str, ...]:
    repositories = _coerce_list(value)
    invalid = [name for name in repositories if not GITHUB_REPOSITORY_PATTERN.fullmatch(name)]
    if invalid:
        raise BlogPostValidationError(
            f"{source_path}: featured_repositories must use owner/name: {', '.join(invalid)}."
        )
    return repositories


def _reading_time_minutes(rendered_html: str) -> int:
    word_count = len(re.findall(r"\w+", _plain_text_from_html(rendered_html)))
    return max(1, round(word_count / 220))


def _plain_text_from_html(html: str) -> str:
    return re.sub(r"\s+", " ", strip_tags(html)).strip()


def _validate_source_path(source_path: Path, content_dir: Path) -> None:
    if not source_path.is_relative_to(content_dir):
        raise BlogPostNotFound
    if source_path.suffix != ".md" or not source_path.exists():
        raise BlogPostNotFound
    if not is_blog_slug(source_path.stem):
        raise BlogPostValidationError(
            f"{source_path}: filename must be a lowercase URL slug like 'best-django-repos.md'."
        )


def _split_frontmatter(source_path: Path) -> tuple[dict, str]:
    try:
        text = source_path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise BlogPostNotFound from exc
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise BlogPostValidationError(f"{source_path}: missing YAML frontmatter block.")

    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            metadata_text = "\n".join(lines[1:index])
            body = "\n".join(lines[index + 1 :]).strip()
            try:
                metadata = yaml.safe_load(metadata_text) or {}
            except yaml.YAMLError as exc:
                raise BlogPostValidationError(f"{source_path}: invalid YAML frontmatter.") from exc
            if not isinstance(metadata, dict):
                raise BlogPostValidationError(f"{source_path}: frontmatter must be a mapping.")
            return metadata, body

    raise BlogPostValidationError(f"{source_path}: frontmatter block is not closed.")


def load_blog_post(
    source_path: Path, content_dir: Path | None = None, section: str = "blog"
) -> BlogPost:
    content_dir = (content_dir or _section_dir(section)).resolve()
    source_path = source_path.resolve()
    _validate_source_path(source_path, content_dir)

    metadata, content = _split_frontmatter(source_path)
    missing_fields = [
        field for field in BLOG_REQUIRED_FRONTMATTER if not _coerce_string(metadata.get(field))
    ]
    if missing_fields:
        missing = ", ".join(missing_fields)
        raise BlogPostValidationError(f"{source_path}: missing required frontmatter: {missing}.")

    slug = source_path.stem
    published_at = _coerce_datetime(metadata.get("published_at"), "published_at", source_path)
    updated_at = (
        _coerce_datetime(metadata.get("updated_at"), "updated_at", source_path)
        if metadata.get("updated_at")
        else published_at
    )
    canonical_url = _coerce_string(metadata.get("canonical_url")) or section_detail_url(
        section, slug
    )

    html = render_blog_markdown(
        content, heading_anchors=bool(metadata.get("heading_anchors", False))
    )
    author_type = _coerce_string(metadata.get("author_type")) or "Person"
    if author_type not in {"Person", "Organization"}:
        raise BlogPostValidationError(f"{source_path}: author_type must be Person or Organization.")

    image = _coerce_string(metadata.get("image"))
    image_alt = _coerce_string(metadata.get("image_alt"))
    if not image and not image_alt:
        image_alt = "Browse Awesome — The awesome list index, illustrated with binoculars"

    return BlogPost(
        slug=slug,
        title=_coerce_string(metadata.get("title")),
        description=_coerce_string(metadata.get("description")),
        content=content,
        html=html,
        published_at=published_at,
        updated_at=updated_at,
        author=_coerce_string(metadata.get("author")) or BLOG_DEFAULT_AUTHOR,
        author_type=author_type,
        seo_title=_coerce_string(metadata.get("seo_title")),
        meta_description=_coerce_string(metadata.get("meta_description")),
        keywords=_coerce_list(metadata.get("keywords")),
        categories=_coerce_list(metadata.get("categories")),
        tags=_coerce_list(metadata.get("tags")),
        canonical_url=build_absolute_public_url(canonical_url),
        image=image,
        image_alt=image_alt,
        robots=_coerce_string(metadata.get("robots")) or "index, follow",
        reading_time_minutes=_reading_time_minutes(html),
        source_path=source_path,
        faq=_coerce_faq(metadata.get("faq"), source_path),
        featured_repositories=_coerce_repositories(
            metadata.get("featured_repositories"), source_path
        ),
        section=section,
        edition=_coerce_string(metadata.get("edition")),
    )


def list_blog_posts(section: str = "blog") -> list[BlogPost]:
    content_dir = _section_dir(section).resolve()
    if not content_dir.exists():
        return []

    posts = []
    for path in content_dir.glob("*.md"):
        try:
            posts.append(load_blog_post(path, content_dir=content_dir, section=section))
        except (BlogPostNotFound, BlogPostValidationError):
            # The blog.E001 system check reports invalid posts before deploy.
            pass
    return sorted(posts, key=lambda post: (post.published_at, post.slug), reverse=True)


def list_best_pages() -> list[BlogPost]:
    return sorted(list_blog_posts("best"), key=lambda page: page.title)


# Markdown links from a guide to a catalog list page, e.g. ](/lists/awesome-agents/).
BEST_PAGE_LIST_LINK_PATTERN = re.compile(r"\]\(/lists/([a-z0-9][a-z0-9-]*)/[)?#]")


@dataclass(frozen=True)
class BestPageLinkIndex:
    pages: tuple[BlogPost, ...]
    by_list_slug: dict[str, tuple[BlogPost, ...]]
    by_repository: dict[str, tuple[BlogPost, ...]]


def _best_pages_signature(content_dir: Path) -> tuple[tuple[str, int], ...]:
    if not content_dir.exists():
        return ()
    return tuple((path.name, path.stat().st_mtime_ns) for path in sorted(content_dir.glob("*.md")))


_best_page_link_index_cache: dict[tuple, BestPageLinkIndex] = {}


def best_page_link_index() -> BestPageLinkIndex:
    """Map catalog lists and featured repositories to the /best/ guides that use them.

    Rebuilt only when a guide file changes, so catalog pages do not re-render every
    guide's Markdown on each request.
    """
    content_dir = get_best_pages_dir().resolve()
    key = (str(content_dir), _best_pages_signature(content_dir))
    cached = _best_page_link_index_cache.get(key)
    if cached is not None:
        return cached

    pages = tuple(list_best_pages())
    by_list_slug: dict[str, list[BlogPost]] = {}
    by_repository: dict[str, list[BlogPost]] = {}
    for page in pages:
        for list_slug in dict.fromkeys(BEST_PAGE_LIST_LINK_PATTERN.findall(page.content)):
            by_list_slug.setdefault(list_slug, []).append(page)
        for full_name in dict.fromkeys(name.lower() for name in page.featured_repositories):
            by_repository.setdefault(full_name, []).append(page)

    index = BestPageLinkIndex(
        pages=pages,
        by_list_slug={slug: tuple(pages) for slug, pages in by_list_slug.items()},
        by_repository={name: tuple(pages) for name, pages in by_repository.items()},
    )
    _best_page_link_index_cache.clear()
    _best_page_link_index_cache[key] = index
    return index


def cached_best_pages() -> tuple[BlogPost, ...]:
    """All /best/ guides sorted by title, from the per-mtime cache for site-wide links."""
    return best_page_link_index().pages


def best_pages_for_list(list_slug: str) -> tuple[BlogPost, ...]:
    return best_page_link_index().by_list_slug.get(list_slug, ())


def best_pages_for_repository(full_name: str) -> tuple[BlogPost, ...]:
    return best_page_link_index().by_repository.get(full_name.lower(), ())


def get_blog_post(slug: str, section: str = "blog") -> BlogPost:
    if not is_blog_slug(slug):
        raise BlogPostNotFound

    content_dir = _section_dir(section).resolve()
    source_path = (content_dir / f"{slug}.md").resolve()
    return load_blog_post(source_path, content_dir=content_dir, section=section)


def get_best_page(slug: str) -> BlogPost:
    return get_blog_post(slug, section="best")


def iter_blog_post_validation_errors() -> list[BlogPostValidationError]:
    errors = []
    for section in ("blog", "best"):
        content_dir = _section_dir(section).resolve()
        if not content_dir.exists():
            continue

        for source_path in content_dir.glob("*.md"):
            try:
                load_blog_post(source_path, content_dir=content_dir, section=section)
            except BlogPostValidationError as exc:
                errors.append(exc)
            except BlogPostNotFound:
                pass
    return errors


def guides_index_url() -> str:
    return build_absolute_public_url(reverse("guides:index"))


def guide_topics(*sections: list[BlogPost]) -> list[str]:
    """Chip labels: each section's topics by post count (then name), sections in order."""
    topics: list[str] = []
    for posts in sections:
        counts: dict[str, int] = {}
        for post in posts:
            if post.topic:
                counts[post.topic] = counts.get(post.topic, 0) + 1
        for topic in sorted(counts, key=lambda name: (-counts[name], name)):
            if topic not in topics:
                topics.append(topic)
    return topics


def blog_post_schema(post: BlogPost) -> dict:
    schema = {
        "@context": "https://schema.org",
        "@type": "Article" if post.is_best_page else "BlogPosting",
        "headline": post.title,
        "description": post.seo_description,
        "image": post.image_url,
        "url": post.canonical_url,
        "datePublished": post.published_at.isoformat(),
        "dateModified": post.updated_at.isoformat(),
        "author": {"@type": post.author_type, "name": post.author},
        "publisher": {
            "@type": "Organization",
            "name": BLOG_PUBLISHER_NAME,
            "logo": {
                "@type": "ImageObject",
                "url": build_absolute_public_url(static("brand/apple-touch-icon.png")),
            },
        },
        "articleBody": _plain_text_from_html(post.html),
        "mainEntityOfPage": {"@type": "WebPage", "@id": post.canonical_url},
    }
    keywords = post.metadata_keywords
    if keywords:
        schema["keywords"] = list(keywords)
    if post.categories:
        schema["articleSection"] = list(post.categories)
    return schema


def faq_schema(post: BlogPost) -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in post.faq
        ],
    }


def repository_roundup_schema(post: BlogPost) -> dict:
    graph = [
        {key: value for key, value in blog_breadcrumb_schema(post).items() if key != "@context"}
    ]
    if post.featured_repositories:
        graph.append(
            {
                "@type": "ItemList",
                "name": post.title,
                "url": post.canonical_url,
                "numberOfItems": len(post.featured_repositories),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": position,
                        "item": {
                            "@type": "SoftwareSourceCode",
                            "name": name,
                            "codeRepository": f"https://github.com/{name}",
                            "url": f"https://github.com/{name}",
                        },
                    }
                    for position, name in enumerate(post.featured_repositories, start=1)
                ],
            }
        )
    if post.faq:
        graph.append(faq_schema(post))
    return {"@context": "https://schema.org", "@graph": graph}


def blog_breadcrumb_schema(post: BlogPost) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": position, "name": name, "item": url}
            for position, (name, url) in enumerate(
                (
                    ("Home", build_absolute_public_url(reverse("landing"))),
                    ("Guides", guides_index_url()),
                    (post.title, post.canonical_url),
                ),
                start=1,
            )
        ],
    }


def repository_shortlist_schema(post: BlogPost) -> dict:
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "HowTo",
                "name": post.title,
                "description": post.description,
                "url": post.canonical_url,
                "step": [
                    {"@type": "HowToStep", "position": position, "name": name}
                    for position, name in enumerate(
                        (
                            "Define the job",
                            "Build a shortlist",
                            "Read the signals",
                            "Check upstream evidence",
                            "Test the smallest real use case",
                        ),
                        start=1,
                    )
                ],
            },
            {
                key: value
                for key, value in blog_breadcrumb_schema(post).items()
                if key != "@context"
            },
        ],
    }


def django_dependency_schema(post: BlogPost) -> dict:
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "HowTo",
                "name": post.title,
                "description": post.description,
                "url": post.canonical_url,
                "step": [
                    {"@type": "HowToStep", "position": position, "name": name}
                    for position, name in enumerate(
                        (
                            "Start with a discovery filter, not a verdict",
                            "Open the original file and fix the revision",
                            "Work through the factory_boy match",
                            "Contrast a project dependency with an application decision",
                        ),
                        start=1,
                    )
                ],
            },
            {
                key: value
                for key, value in blog_breadcrumb_schema(post).items()
                if key != "@context"
            },
        ],
    }


def license_discovery_schema(post: BlogPost) -> dict:
    schema = repository_shortlist_schema(post)
    schema["@graph"][0]["step"] = [
        {"@type": "HowToStep", "position": position, "name": name}
        for position, name in enumerate(
            (
                "Filter GitHub repositories by a stored license label",
                "Remove the license filter before ruling out a candidate",
                "Read the upstream files at a fixed revision",
                "Keep a license-evidence note, not a pass badge",
            ),
            start=1,
        )
    ]
    return schema


DJANGO_HISTORY_STEPS = (
    "Define the evidence before finding a package",
    "Run the fixture in a disposable environment",
    "Read stored state and history separately",
    "Test supported alternatives without hiding the default",
    "Check PostgreSQL bulk and raw-SQL paths separately",
    "Turn the result into a shortlist decision",
)


def django_history_outline():
    return [
        {"id": f"history-step-{position}", "name": name, "position": position}
        for position, name in enumerate(DJANGO_HISTORY_STEPS, start=1)
    ]


def django_history_html(post: BlogPost) -> str:
    # Add only fixed trusted anchors after sanitization; do not expand Markdown permissions.
    html = post.html
    for step in django_history_outline():
        heading = f"<h2>{step['position']}. {step['name']}</h2>"
        html = html.replace(
            heading, f'<h2 id="{step["id"]}">{step["position"]}. {step["name"]}</h2>'
        )
    return html


def django_history_schema(post: BlogPost) -> dict:
    schema = repository_shortlist_schema(post)
    schema["@graph"][0]["step"] = [
        {"@type": "HowToStep", "position": step["position"], "name": step["name"]}
        for step in django_history_outline()
    ]
    return schema


def mcp_discovery_schema(post: BlogPost) -> dict:
    schema = repository_shortlist_schema(post)
    schema["@graph"][0]["step"] = [
        {"@type": "HowToStep", "position": position, "name": name}
        for position, name in enumerate(
            (
                "Connect to the public catalog",
                "Find the list before searching its projects",
                "Search a bounded set, not an imaginary complete list",
                "Inspect the repository without hiding missing context",
                "Turn the response into a checkable decision",
            ),
            start=1,
        )
    ]
    schema["@graph"].append(
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": question,
                    "acceptedAnswer": {"@type": "Answer", "text": answer},
                }
                for question, answer in (
                    (
                        "Why not ask the agent to search GitHub directly?",
                        "Do that when you need a repository outside this index or current source, "
                        "issues, and release information. Browse Awesome is useful when "
                        "curated-list membership and consistent catalog filters help narrow "
                        "the search. The two approaches can complement each other.",
                    ),
                    (
                        "Does a successful tool call mean the search is complete?",
                        "No. Check the returned pagination and state how many pages you examined. "
                        "Scope, query terms, and filters also exclude possibilities. Stop when you "
                        "have enough evidence for the next decision, not when you can claim "
                        "to have reviewed every project.",
                    ),
                    (
                        "What should I do if the tools are unavailable?",
                        "Check the endpoint and your client's remote Streamable HTTP support. "
                        "Do not silently replace a failed lookup with invented tool results. "
                        "You can continue the same task in the public catalog, then reconnect "
                        "the agent when the client issue is resolved.",
                    ),
                )
            ],
        }
    )
    return schema


def archive_testing_schema(post: BlogPost) -> dict:
    schema = repository_shortlist_schema(post)
    schema["@graph"][0]["step"] = [
        {"@type": "HowToStep", "position": position, "name": name}
        for position, name in enumerate(
            (
                "Choose what must survive",
                "Save the page and record the capture",
                "Reopen without the original site",
                "Check recovery separately",
            ),
            start=1,
        )
    ]
    schema["@graph"].append(
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": question,
                    "acceptedAnswer": {"@type": "Answer", "text": answer},
                }
                for question, answer in (
                    (
                        "Does saving a bookmark save the page?",
                        "Not necessarily. A bookmark can store only the original URL. Check "
                        "whether your chosen tool also captures the page content, and test "
                        "the saved result without access to the original site.",
                    ),
                    (
                        "Does an offline copy prove that my backups work?",
                        "No. Opening a saved page tests that capture. Backup recovery is a "
                        "separate test: restore a copy into a clean location or instance, "
                        "then check that you can find and open it.",
                    ),
                    (
                        "Should every part of a saved page work offline?",
                        "Only if that is part of your requirement. Text, images, downloadable "
                        "files, links, and interactive features have different dependencies. "
                        "Record what must survive before testing, and report missing behavior "
                        "instead of assuming it was captured.",
                    ),
                )
            ],
        }
    )
    return schema


def guides_index_schema(best_pages: list[BlogPost], posts: list[BlogPost]) -> dict:
    items = [*best_pages, *posts]
    return {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": GUIDES_TITLE,
        "description": GUIDES_DESCRIPTION,
        "url": guides_index_url(),
        "publisher": {
            "@type": "Organization",
            "name": BLOG_PUBLISHER_NAME,
            "logo": {
                "@type": "ImageObject",
                "url": build_absolute_public_url(static("brand/apple-touch-icon.png")),
            },
        },
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(items),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": position,
                    "name": item.title,
                    "url": item.canonical_url,
                }
                for position, item in enumerate(items, start=1)
            ],
        },
    }


def json_ld(payload: dict) -> str:
    return json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
