import random
from urllib.parse import quote, urlencode

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.syndication.views import Feed
from django.core.cache import cache
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.db.models import Count, Max, Q, Sum
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from django.views.generic import DetailView, FormView, ListView
from django_q.tasks import async_task

from apps.blog.services import best_pages_for_list, best_pages_for_repository, json_ld
from apps.core.analytics import queue_track_event
from apps.core.models import Profile
from apps.repos.badges import repository_badge_svg
from apps.repos.cache import (
    PUBLIC_REPOSITORY_FILTER_OPTIONS_CACHE_KEY,
    PUBLIC_REPOSITORY_FILTER_OPTIONS_CACHE_TIMEOUT_SECONDS,
)
from apps.repos.discovery import (
    awesome_list_directory_meta,
    awesome_list_directory_schema,
    awesome_list_starting_points,
    python_cli_comparison,
    repository_file_starting_points,
    repository_stack_starting_points,
)
from apps.repos.editorial import get_list_intro
from apps.repos.explore import (
    BEST_MATCH_LENS,
    DEFAULT_LENS,
    LENSES,
    attach_issue_excerpts,
    attach_list_previews,
    attach_repository_sparklines,
    cached_lens_repository_ids,
    catalog_facets,
    hidden_gem_queryset,
    language_mix,
    lens_headline,
    lens_is_unrefined,
    lens_params,
    more_from_owner,
    order_by_id_position,
    random_repository_pool,
    render_readme_preview,
    repository_language_counts,
    resolve_lens,
)
from apps.repos.filter_headings import filter_heading
from apps.repos.forms import AwesomeListRequestForm, NewsletterSubscriptionForm
from apps.repos.list_mentions import counted_list_items_prefetch, list_mention_count
from apps.repos.list_topics import lists_with_topic
from apps.repos.models import (
    AwesomeList,
    NewsletterCadence,
    NewsletterSubscription,
    Repository,
    RepositoryLike,
    RepositoryNewsletterIssue,
    RepositorySnapshot,
)
from apps.repos.newsletters import (
    NewsletterSubscriptionLimitExceeded,
    disable_repository_newsletter_tracking,
    unsubscribe_newsletter,
    upsert_newsletter_subscription_with_status,
)
from apps.repos.og_images import (
    OG_IMAGE_CACHE_TIMEOUT_SECONDS,
    build_repository_og_image_data,
    render_repository_og_image,
)
from apps.repos.search_services import (
    awesome_list_search_queryset,
    list_search_text,
    sorts_lists_by_relevance,
    visible_awesome_list_item_count,
)
from apps.repos.search_terms import github_query, spelling_suggestion
from apps.repos.services import (
    RECENT_REPOSITORY_GROWTH_DAYS,
    REPOSITORY_HAS_FILE_FILTER_OPTIONS,
    annotate_repository_recent_growth_metrics,
    awesome_list_directory_totals,
    awesome_list_history_chart_data,
    awesome_list_repository_queryset,
    minimum_age_cutoff,
    repository_has_file_filters,
    repository_history_chart_data,
    repository_json_value_counts,
    repository_performance_summary,
    repository_search_queryset,
    similar_repositories_for_repository,
    sorts_by_relevance,
    visible_repository_queryset,
    with_repository_like_state,
)
from apps.repos.stack_detection import package_manager_label, stack_label

AWESOME_LIST_SCAN_TASK_GROUP = "Scan awesome list"
MISSING_REPOSITORY_DISCOVERY_TASK_GROUP = "Manual awesome-list missing repo discovery"
REPOSITORY_REFRESH_TASK_GROUP = "Refresh repositories"
NEWSLETTER_COMMIT_POLL_TASK_GROUP = "Poll repository newsletter commits"
AWESOME_LIST_REQUEST_RATE_LIMIT = 5
AWESOME_LIST_REQUEST_RATE_LIMIT_WINDOW_SECONDS = 60 * 60
AI_DEVELOPMENT_VISIBLE_PATH_LIMIT = 6
AI_DEVELOPMENT_DETAIL_PATH_LIMIT = 24
AI_DEVELOPMENT_VISIBLE_TOOL_LIMIT = 5
REPOSITORY_DEPENDENCY_FILE_PREVIEW_LIMIT = 8


def repository_og_image(request, owner: str, name: str):
    repository = get_object_or_404(Repository, full_name=f"{owner}/{name}")
    data = build_repository_og_image_data(repository)
    image_bytes = cache.get(data.cache_key)
    if image_bytes is None:
        image_bytes = render_repository_og_image(data)
        cache.set(data.cache_key, image_bytes, OG_IMAGE_CACHE_TIMEOUT_SECONDS)

    response = HttpResponse(image_bytes, content_type="image/png")
    response["Cache-Control"] = f"public, max-age={OG_IMAGE_CACHE_TIMEOUT_SECONDS}"
    return response


def _repository_path_url(repository: Repository, path: str, kind: str) -> str:
    branch = quote(repository.default_branch or "main", safe="/")
    normalized_path = quote(path.lstrip("/"), safe="/")
    path_type = "tree" if kind == "directory" else "blob"
    return f"{repository.url.rstrip('/')}/{path_type}/{branch}/{normalized_path}"


def _ai_development_signal_summary(repository: Repository):
    normalized_signals = []
    seen_paths = set()

    for signal in repository.ai_development_signals or []:
        if not isinstance(signal, dict):
            continue

        path = str(signal.get("path") or "").strip()
        if not path:
            continue

        path_key = path.lower()
        if path_key in seen_paths:
            continue

        seen_paths.add(path_key)
        kind = signal.get("kind") if signal.get("kind") in {"directory", "file"} else "file"
        tool = str(signal.get("tool") or "AI agent").strip() or "AI agent"
        normalized_signals.append(
            {
                "path": path,
                "path_key": path_key,
                "kind": kind,
                "kind_label": "dir" if kind == "directory" else "file",
                "tool": tool,
                "signal": signal.get("signal") or "",
                "url": _repository_path_url(repository, path, kind),
            }
        )

    normalized_signals.sort(key=lambda item: item["path_key"])

    tool_counts = {}
    for signal in normalized_signals:
        tool_counts[signal["tool"]] = tool_counts.get(signal["tool"], 0) + 1

    tools = [
        {"name": tool, "count": count}
        for tool, count in sorted(tool_counts.items(), key=lambda item: item[0].lower())
    ]

    key_signals = []
    covered_prefixes = []
    for signal in normalized_signals:
        if any(signal["path_key"].startswith(prefix) for prefix in covered_prefixes):
            continue

        key_signals.append(signal)
        if signal["kind"] == "directory":
            covered_prefixes.append(f"{signal['path_key'].rstrip('/')}/")

    visible_signals = key_signals[:AI_DEVELOPMENT_VISIBLE_PATH_LIMIT]
    detail_signals = normalized_signals[:AI_DEVELOPMENT_DETAIL_PATH_LIMIT]
    total_count = len(normalized_signals)

    return {
        "has_signals": bool(normalized_signals),
        "total_count": total_count,
        "file_count": sum(1 for signal in normalized_signals if signal["kind"] == "file"),
        "directory_count": sum(1 for signal in normalized_signals if signal["kind"] == "directory"),
        "tools": tools,
        "visible_tools": tools[:AI_DEVELOPMENT_VISIBLE_TOOL_LIMIT],
        "extra_tool_count": max(len(tools) - AI_DEVELOPMENT_VISIBLE_TOOL_LIMIT, 0),
        "visible_signals": visible_signals,
        "hidden_signal_count": max(len(key_signals) - len(visible_signals), 0),
        "detail_signals": detail_signals,
        "detail_hidden_count": max(total_count - len(detail_signals), 0),
        "show_detail_signals": total_count > len(visible_signals),
    }


def _json_positive_int(value) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return 0
    return max(number, 0)


def _repository_dependency_files(repository) -> list[dict]:
    return [item for item in (repository.dependency_files or []) if isinstance(item, dict)]


def _repository_visible_dependency_files(dependency_files: list[dict]) -> list[dict]:
    return dependency_files[:REPOSITORY_DEPENDENCY_FILE_PREVIEW_LIMIT]


def _repository_detail_summary(repository, awesome_list_items, dependency_files) -> dict:
    dependency_total = sum(
        _json_positive_int(item.get("dependency_count")) for item in dependency_files
    )
    return {
        "awesome_list_count": len(awesome_list_items),
        "dependency_file_count": len(dependency_files),
        "dependency_total": dependency_total,
        "ecosystem_count": len(repository.dependency_ecosystems or []),
        "generated_tag_count": len(repository.generated_tags or []),
        "package_manager_count": len(repository.package_managers or []),
        "stack_signal_count": len(repository.stack_signals or []),
        "topic_count": len(repository.topics or []),
    }


REPOSITORY_FILTER_PARAM_NAMES = (
    "q",
    "mode",
    "list",
    "also_in",
    "language",
    "topic",
    "generated_tag",
    "framework",
    "stack",
    "package_manager",
    "license",
    "has_file",
    "min_stars",
    "max_stars",
    "updated_days",
    "created_days",
    "unmaintained_days",
    "min_age_years",
    "min_velocity_percent",
    "min_star_growth_percent",
    "min_liability_percent",
    "archived",
    "ai_development",
    "sort_direction",
)
REPOSITORY_SORT_LABELS = {
    "stars": "Stars",
    "forks": "Forks",
    "recent": "Recently updated",
    "created": "Recently created",
    "oldest": "Oldest first commit",
    "commits": "Commits",
    "velocity": "Commit velocity",
    "commits_growth_7d": "7-day commit gain",
    "star_growth": "Star growth",
    "stars_growth_7d": "7-day star gain",
    "liability": "Star growth",
    "awesome": "Awesome-list mentions",
    "least_awesome": "Fewest list mentions",
    "gems": "Hidden-gem score",
    "name": "Name",
}
REPOSITORY_FILTER_LABELS = {
    "q": "Search",
    "mode": "Mode",
    "list": "List",
    "also_in": "Also in list",
    "language": "Language",
    "topic": "Topic",
    "generated_tag": "Tag",
    "framework": "Framework",
    "stack": "Framework",
    "package_manager": "Package manager",
    "license": "License label",
    "has_file": "Has file",
    "min_stars": "Min stars",
    "max_stars": "Max stars",
    "updated_days": "Updated",
    "created_days": "Created",
    "unmaintained_days": "Unmaintained",
    "min_age_years": "Age",
    "min_velocity_percent": "Velocity",
    "min_star_growth_percent": "Star growth",
    "min_liability_percent": "Star growth",
    "archived": "Archived",
    "ai_development": "AI dev",
    "sort": "Sort",
    "sort_direction": "Direction",
}
REPOSITORY_FILTER_VALUE_LABELS = {
    "mode": {"semantic": "Semantic relevance"},
    "archived": {"yes": "Archived only", "no": "Active only"},
    "ai_development": {"yes": "Has signals", "no": "No signals"},
    "sort_direction": {"asc": "Ascending", "desc": "Descending"},
}
REPOSITORY_PERCENT_FILTER_PARAM_NAMES = (
    "min_velocity_percent",
    "min_star_growth_percent",
    "min_liability_percent",
)


def _require_superuser(request):
    if not request.user.is_superuser:
        raise PermissionDenied("Only superusers can queue repository scans.")


def _active_awesome_list_or_404(slug: str):
    return get_object_or_404(AwesomeList.objects.filter(is_active=True), slug=slug)


@login_required(login_url="account_login")
@require_POST
def queue_awesome_list_rescan(request, slug: str):
    _require_superuser(request)
    awesome_list = _active_awesome_list_or_404(slug)
    transaction.on_commit(
        lambda: async_task(
            "apps.repos.tasks.sync_awesome_list_task",
            awesome_list.id,
            group=AWESOME_LIST_SCAN_TASK_GROUP,
        )
    )
    messages.success(request, f"Queued a rescan for {awesome_list.name}.")
    return redirect(awesome_list.get_absolute_url())


@login_required(login_url="account_login")
@require_POST
def queue_awesome_list_missing_repo_discovery(request, slug: str):
    _require_superuser(request)
    awesome_list = _active_awesome_list_or_404(slug)
    transaction.on_commit(
        lambda: async_task(
            "apps.repos.tasks.enqueue_missing_repositories_for_awesome_list_task",
            awesome_list.id,
            group=MISSING_REPOSITORY_DISCOVERY_TASK_GROUP,
        )
    )
    messages.success(request, f"Queued missing repository discovery for {awesome_list.name}.")
    return redirect(awesome_list.get_absolute_url())


@login_required(login_url="account_login")
@require_POST
def queue_repository_rescan(request, owner: str, name: str):
    _require_superuser(request)
    repository = get_object_or_404(Repository, full_name=f"{owner}/{name}")
    transaction.on_commit(
        lambda: async_task(
            "apps.repos.tasks.refresh_repository_task",
            repository.id,
            repository.full_name,
            group=REPOSITORY_REFRESH_TASK_GROUP,
        )
    )
    messages.success(request, f"Queued a rescan for {repository.full_name}.")
    return redirect(repository.get_absolute_url())


@login_required(login_url="account_login")
@require_POST
def upsert_repository_newsletter_subscription(request, owner: str, name: str):
    repository = get_object_or_404(Repository, full_name=f"{owner}/{name}")
    next_url = _safe_repository_next_url(request, repository)
    form = NewsletterSubscriptionForm(request.POST)
    if not form.is_valid():
        messages.error(request, "Choose a valid delivery email and cadence.")
        return redirect(next_url)

    try:
        subscription_update = upsert_newsletter_subscription_with_status(
            user=request.user,
            repository=repository,
            email=form.cleaned_data["email"],
            cadence=form.cleaned_data["cadence"],
        )
    except NewsletterSubscriptionLimitExceeded:
        messages.error(
            request,
            (
                "You can follow up to "
                f"{settings.NEWSLETTER_MAX_ACTIVE_SUBSCRIPTIONS_PER_USER} "
                "repository update newsletters."
            ),
        )
        return redirect(next_url)
    subscription = subscription_update.subscription
    if subscription_update.tracking_started:
        transaction.on_commit(
            lambda: async_task(
                "apps.repos.tasks.poll_tracked_repository_commits_task",
                repository.id,
                group=NEWSLETTER_COMMIT_POLL_TASK_GROUP,
            )
        )
    messages.success(
        request,
        (
            f"{repository.full_name} newsletter is tracking and will send "
            f"{subscription.get_cadence_display().lower()} updates to {subscription.email}."
        ),
    )
    return redirect(next_url)


def _safe_repository_next_url(request, repository: Repository) -> str:
    next_url = request.POST.get("next") or repository.get_absolute_url()
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return repository.get_absolute_url()
    return next_url


def _repository_newsletter_subscription_context(request, repository: Repository) -> dict:
    context = {"newsletter_subscription": None, "newsletter_form": None}
    if not request.user.is_authenticated:
        return context

    subscription = (
        NewsletterSubscription.objects.filter(
            user=request.user,
            repository=repository,
            is_active=True,
        )
        .order_by("-created_at")
        .first()
    )
    context["newsletter_subscription"] = subscription
    context["newsletter_form"] = NewsletterSubscriptionForm(
        initial={
            "email": subscription.email if subscription else request.user.email,
            "cadence": subscription.cadence if subscription else NewsletterCadence.WEEKLY,
        }
    )
    return context


@login_required(login_url="account_login")
@require_POST
def disable_repository_newsletter(request, owner: str, name: str):
    _require_superuser(request)
    repository = get_object_or_404(Repository, full_name=f"{owner}/{name}")
    disable_repository_newsletter_tracking(repository)
    messages.success(request, f"Stopped newsletter tracking for {repository.full_name}.")
    return redirect(repository.get_absolute_url())


@login_required(login_url="account_login")
@require_POST
def toggle_repository_like(request, owner: str, name: str):
    repository = get_object_or_404(Repository, full_name=f"{owner}/{name}")
    like, created = RepositoryLike.objects.get_or_create(
        repository=repository,
        user=request.user,
    )
    if created:
        repository.is_liked = True
        is_first_repository_like = (
            not RepositoryLike.objects.filter(user=request.user).exclude(pk=like.pk).exists()
        )
    else:
        like.delete()
        repository.is_liked = False
        is_first_repository_like = False

    queue_track_event(
        event_name="repository_liked" if created else "repository_unliked",
        profile_id=request.user.profile.id,
        properties={
            "repository_id": repository.id,
            "repository_full_name": repository.full_name,
            "repository_language": repository.language,
            "repository_stars": repository.stars,
        },
        source_function="toggle_repository_like",
    )

    next_url = request.POST.get("next") or repository.get_absolute_url()
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = repository.get_absolute_url()

    if request.headers.get("HX-Request") == "true":
        return render(
            request,
            "repos/_repository_like_button.html",
            {
                "repository": repository,
                "next_url": next_url,
                "is_first_repository_like": is_first_repository_like,
            },
        )

    return redirect(next_url)


def repository_badge(request, owner: str, name: str):
    repository = get_object_or_404(
        Repository.objects.annotate(awesome_count=list_mention_count()),
        full_name=f"{owner}/{name}",
    )
    try:
        days = int(request.GET.get("days", "7"))
    except ValueError:
        days = 7
    svg = repository_badge_svg(
        repository,
        metric=request.GET.get("metric", "stars"),
        theme=request.GET.get("theme", "light"),
        variant=request.GET.get("variant", "history"),
        days=days,
    )
    response = HttpResponse(svg, content_type="image/svg+xml; charset=utf-8")
    response["Cache-Control"] = "public, max-age=3600"
    response["X-Content-Type-Options"] = "nosniff"
    return response


def awesome_list_request_client_ip(request) -> str:
    # X-Forwarded-For is only safe behind a trusted proxy that strips spoofed headers.
    return request.META.get("REMOTE_ADDR", "unknown")


def awesome_list_request_rate_limit_key(request) -> str:
    return f"awesome-list-request:{awesome_list_request_client_ip(request)}"


def labeled_repository_value_counts(field_name: str, labeler, **kwargs) -> list[dict]:
    return [
        {**row, "label": labeler(row["name"])}
        for row in repository_json_value_counts(field_name, **kwargs)
    ]


def public_repository_filter_options() -> dict:
    options = cache.get(PUBLIC_REPOSITORY_FILTER_OPTIONS_CACHE_KEY)
    if options is not None:
        return options

    base_queryset = visible_repository_queryset()
    options = {
        "awesome_lists": list(
            AwesomeList.objects.filter(is_active=True)
            .annotate(repo_count=visible_awesome_list_item_count())
            .order_by("name")
        ),
        "languages": list(
            base_queryset.exclude(language="")
            .values_list("language", flat=True)
            .distinct()
            .order_by("language")
        ),
        "license_options": list(
            base_queryset.exclude(license_name="")
            .values_list("license_name", flat=True)
            .distinct()
            .order_by("license_name")
        ),
        "topic_options": repository_json_value_counts("topics"),
        "generated_tag_options": repository_json_value_counts("generated_tags"),
        "stack_options": labeled_repository_value_counts("detected_stacks", stack_label),
        "package_manager_options": labeled_repository_value_counts(
            "package_managers",
            package_manager_label,
        ),
        "language_counts": repository_language_counts(base_queryset),
        "total_repositories": base_queryset.count(),
        "total_lists": AwesomeList.objects.filter(is_active=True).count(),
    }
    cache.set(
        PUBLIC_REPOSITORY_FILTER_OPTIONS_CACHE_KEY,
        options,
        PUBLIC_REPOSITORY_FILTER_OPTIONS_CACHE_TIMEOUT_SECONDS,
    )
    return options


def attach_repository_snapshot_counts(repositories):
    repository_list = list(repositories)
    repository_ids = [
        repository.pk
        for repository in repository_list
        if "snapshot_count" not in repository.__dict__
    ]
    if not repository_ids:
        return repository_list

    snapshot_counts = dict(
        RepositorySnapshot.objects.filter(repository_id__in=repository_ids)
        .values_list("repository_id")
        .annotate(total=Count("id"))
    )
    for repository in repository_list:
        if "snapshot_count" not in repository.__dict__:
            repository.snapshot_count = snapshot_counts.get(repository.pk, 0)
    return repository_list


def repository_search_params(request):
    params = request.GET.copy()
    params.pop("page", None)
    return params


def repository_filters_applied(params, *, include_sort: bool = False) -> bool:
    names = REPOSITORY_FILTER_PARAM_NAMES + (("sort",) if include_sort else ())
    return any(params.get(name) for name in names)


def empty_search_recovery(params, search_url: str, search) -> dict:
    """Explain an empty search when the query itself was the problem."""
    q = (params.get("q") or "").strip()
    if not q:
        return {}
    address = github_query(q)
    if address:
        full_name = "/".join(address)
        tracked_list = AwesomeList.objects.filter(
            is_active=True, repo_full_name__iexact=full_name
        ).first()
        # Known repositories can still be filtered out or hidden from search.
        known = Repository.objects.filter(full_name__iexact=full_name)
        if not address[1] or (tracked_list is None and known.exists()):
            return {}
        return {"missing_repository": full_name, "missing_repository_list": tracked_list}
    if params.get("mode") == "semantic":
        return {}
    suggestion = spelling_suggestion(q)
    if not suggestion:
        return {}
    retry = params.copy()
    retry.pop("page", None)
    retry["q"] = suggestion
    if not search(lens_params(retry)).exists():
        return {}
    return {
        "spelling_retry": {"query": suggestion, "url": f"{search_url}?{retry.urlencode()}"},
    }


def active_filter_names(params) -> list[str]:
    return [name for name in REPOSITORY_FILTER_PARAM_NAMES if (params.get(name) or "").strip()]


def _repository_params_urlencode(params) -> str:
    if hasattr(params, "urlencode"):
        return params.urlencode()
    return urlencode(params, doseq=True)


def repository_filter_remove_querystring(params, name: str, value: str | None = None) -> str:
    next_params = params.copy()
    next_params.pop("page", None)
    if name == "has_file" and value is not None:
        remaining_files = [
            file_path
            for file_path in repository_has_file_filters(next_params)
            if file_path != value
        ]
        if hasattr(next_params, "setlist"):
            next_params.setlist("has_file", remaining_files)
        elif remaining_files:
            next_params["has_file"] = remaining_files
        else:
            next_params.pop("has_file", None)
        return _repository_params_urlencode(next_params)

    names_to_remove = {name}
    if name in {"framework", "stack"}:
        names_to_remove.update({"framework", "stack"})
    elif name in {"min_star_growth_percent", "min_liability_percent"}:
        names_to_remove.update({"min_star_growth_percent", "min_liability_percent"})
    elif name in {"sort", "sort_direction"}:
        names_to_remove.update({"sort", "sort_direction"})

    for remove_name in names_to_remove:
        next_params.pop(remove_name, None)
    return _repository_params_urlencode(next_params)


def _repository_filter_chip_value(
    name: str,
    value: str,
    sort_labels: dict[str, str],
) -> str | None:
    if name == "updated_days":
        return f"{value} days"
    if name == "created_days":
        return f"last {value} days"
    if name == "unmaintained_days":
        return f"{value}+ days"
    if name == "min_age_years":
        return f"{value}+ years"
    if name in REPOSITORY_PERCENT_FILTER_PARAM_NAMES:
        return f"{value}%+"
    if name == "sort":
        return sort_labels.get(value)
    return REPOSITORY_FILTER_VALUE_LABELS.get(name, {}).get(value, value)


def active_repository_filter_chips(
    params,
    *,
    sort_labels: dict[str, str] | None = None,
) -> list[dict[str, str]]:
    resolved_sort_labels = {**REPOSITORY_SORT_LABELS, **(sort_labels or {})}
    chips = []
    for name in (*REPOSITORY_FILTER_PARAM_NAMES, "sort"):
        if name == "stack" and params.get("framework"):
            continue
        if name == "min_liability_percent" and params.get("min_star_growth_percent"):
            continue
        if name == "has_file":
            for file_path in repository_has_file_filters(params):
                chips.append(
                    {
                        "label": REPOSITORY_FILTER_LABELS[name],
                        "value": file_path,
                        "remove_querystring": repository_filter_remove_querystring(
                            params,
                            name,
                            file_path,
                        ),
                    }
                )
            continue
        value = (params.get(name) or "").strip()
        if not value:
            continue
        value = _repository_filter_chip_value(name, value, resolved_sort_labels)
        if value is None:
            continue
        chips.append(
            {
                "label": REPOSITORY_FILTER_LABELS[name],
                "value": value,
                "remove_querystring": repository_filter_remove_querystring(params, name),
            }
        )
    return chips


def lens_context(params, base_url: str) -> dict:
    """Tabs keep the visitor's search and filters but drop the sort the old lens implied."""
    lens = resolve_lens(params)
    # Without a chosen order, a keyword search on the first tab is sorted by relevance.
    without_sort = {"q": params.get("q"), "mode": params.get("mode")}
    if not (params.get("sort") or "").strip():
        without_sort["sort_direction"] = params.get("sort_direction")
    best_match_lens = BEST_MATCH_LENS if sorts_by_relevance(without_sort) else DEFAULT_LENS
    if lens is DEFAULT_LENS:
        lens = best_match_lens
    tabs = []
    for item in LENSES:
        tab_params = params.copy()
        for name in ("page", "sort", "sort_direction", "view"):
            tab_params.pop(name, None)
        if item is not LENSES[0]:
            tab_params["view"] = item.key
        query = _repository_params_urlencode(tab_params)
        tabs.append(
            {
                "lens": best_match_lens if item is DEFAULT_LENS else item,
                "url": f"{base_url}?{query}" if query else base_url,
                "active": item.key == lens.key,
            }
        )
    return {
        "lens": lens,
        "lens_tabs": tabs,
        "headline_metric": lens_headline(lens, params),
    }


def repository_filter_context(
    *,
    request,
    base_queryset,
    search_url: str,
    reset_url: str,
    awesome_lists=None,
    awesome_list=None,
    profile=None,
    show_list_filter: bool = True,
    show_search_mode: bool = True,
    search_field_class: str = "",
    filter_id_prefix: str = "repo-filter",
    sort_labels: dict[str, str] | None = None,
    languages=None,
    topic_options=None,
    generated_tag_options=None,
    stack_options=None,
    package_manager_options=None,
    license_options=None,
):
    params = repository_search_params(request)
    if not show_list_filter:
        params.pop("list", None)
        params.pop("also_in", None)
    if awesome_lists is None and show_list_filter:
        awesome_lists = (
            AwesomeList.objects.filter(is_active=True)
            .annotate(repo_count=visible_awesome_list_item_count())
            .order_by("name")
        )
    elif awesome_lists is None:
        awesome_lists = []
    if languages is None:
        languages = (
            base_queryset.exclude(language="")
            .values_list("language", flat=True)
            .distinct()
            .order_by("language")
        )
    if license_options is None:
        license_options = (
            base_queryset.exclude(license_name="")
            .values_list("license_name", flat=True)
            .distinct()
            .order_by("license_name")
        )
    if topic_options is None:
        topic_options = repository_json_value_counts(
            "topics",
            awesome_list=awesome_list,
            profile=profile,
        )
    if generated_tag_options is None:
        generated_tag_options = repository_json_value_counts(
            "generated_tags",
            awesome_list=awesome_list,
            profile=profile,
        )
    if stack_options is None:
        stack_options = labeled_repository_value_counts(
            "detected_stacks",
            stack_label,
            awesome_list=awesome_list,
            profile=profile,
        )
    if package_manager_options is None:
        package_manager_options = labeled_repository_value_counts(
            "package_managers",
            package_manager_label,
            awesome_list=awesome_list,
            profile=profile,
        )
    active_filters = active_repository_filter_chips(
        params,
        sort_labels=sort_labels,
    )
    search_only_querystring = urlencode(
        {key: params[key] for key in ("q", "mode") if params.get(key)}
    )
    return {
        "params": params,
        "querystring": params.urlencode(),
        "filters_applied": repository_filters_applied(params),
        "active_repository_filters": active_filters,
        "active_repository_filter_count": len(active_filters),
        "awesome_lists": awesome_lists,
        "languages": languages,
        "license_options": license_options,
        "topic_options": topic_options,
        "generated_tag_options": generated_tag_options,
        "stack_options": stack_options,
        "package_manager_options": package_manager_options,
        "has_file_filter_options": REPOSITORY_HAS_FILE_FILTER_OPTIONS,
        "selected_has_file_filters": repository_has_file_filters(params),
        "filter_id_prefix": filter_id_prefix,
        "search_field_class": search_field_class,
        "show_list_filter": show_list_filter,
        "show_search_mode": show_search_mode,
        "search_action_url": search_url,
        "search_reset_url": reset_url,
        "search_without_license_url": (
            f"{search_url}?{repository_filter_remove_querystring(params, 'license')}"
            if (params.get("license") or "").strip()
            else ""
        ),
        "search_relaxed_url": (
            f"{search_url}?{search_only_querystring}"
            if (params.get("q") or "").strip()
            and any(
                params.get(key) for key in REPOSITORY_FILTER_PARAM_NAMES if key not in {"q", "mode"}
            )
            else ""
        ),
        "recent_repository_growth_days": RECENT_REPOSITORY_GROWTH_DAYS,
        **lens_context(params, search_url),
    }


class RepositorySearchView(ListView):
    template_name = "repos/search.html"
    context_object_name = "repositories"
    paginate_by = 30

    def cached_lens_queryset(self, lens, params):
        """Reuse a cached top list for rankings that scan the whole catalog."""
        if not lens.cached or not lens_is_unrefined(self.request.GET):
            return None
        ranked = repository_search_queryset(params, include_snapshot_metrics=False)
        ids = cached_lens_repository_ids(lens, ranked.filter(**{f"{lens.sort}__gt": 0}))
        if not ids:
            return None
        return order_by_id_position(
            annotate_repository_recent_growth_metrics(
                repository_search_queryset({}, include_snapshot_metrics=False)
            ),
            ids,
        )

    def get_queryset(self):
        lens = resolve_lens(self.request.GET)
        params = lens_params(self.request.GET, lens)
        queryset = self.cached_lens_queryset(lens, params)
        if queryset is None:
            queryset = repository_search_queryset(params, include_snapshot_metrics=False)
            recent_growth_sorts = {"commits_growth_7d", "stars_growth_7d"}
            if (params.get("sort") or "").strip() not in recent_growth_sorts:
                queryset = annotate_repository_recent_growth_metrics(queryset)
        return with_repository_like_state(
            queryset,
            self.request.user,
        ).prefetch_related(
            counted_list_items_prefetch(),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["repositories"] = attach_repository_sparklines(context["repositories"])
        context["object_list"] = context["repositories"]
        context["page_obj"].object_list = context["repositories"]
        search_page = self.request.GET.get("page") or "1"
        profile = getattr(self.request.user, "profile", None)
        if (
            profile is not None
            and repository_filters_applied(
                self.request.GET,
                include_sort=True,
            )
            and search_page == "1"
        ):
            params = repository_search_params(self.request)
            sort = (params.get("sort") or "").strip()
            direction = (params.get("sort_direction") or "").strip().lower()
            queue_track_event(
                event_name="search_performed",
                profile_id=profile.id,
                properties={
                    "has_query": bool((params.get("q") or "").strip()),
                    "mode": "semantic" if (params.get("mode") or "").strip() == "semantic" else "",
                    "results_count": context["page_obj"].paginator.count,
                    "sort": sort if sort in REPOSITORY_SORT_LABELS else "",
                    "sort_direction": direction if direction in {"asc", "desc"} else "",
                    "search_scope": "public_repositories",
                    "filters_applied": repository_filters_applied(params, include_sort=False),
                },
                source_function="RepositorySearchView",
            )
        visible_repositories = visible_repository_queryset()
        filter_options = public_repository_filter_options()
        search_url = reverse("repos:search")
        context.update(
            repository_filter_context(
                request=self.request,
                base_queryset=visible_repositories,
                search_url=search_url,
                reset_url=search_url,
                awesome_lists=filter_options["awesome_lists"],
                languages=filter_options["languages"],
                license_options=filter_options["license_options"],
                topic_options=filter_options["topic_options"],
                generated_tag_options=filter_options["generated_tag_options"],
                stack_options=filter_options["stack_options"],
                package_manager_options=filter_options["package_manager_options"],
                filter_id_prefix="repo-filter",
            )
        )
        context["stack_starting_points"] = (
            repository_stack_starting_points(filter_options["stack_options"])
            if search_page == "1"
            and not repository_filters_applied(self.request.GET, include_sort=True)
            else []
        )
        context["total_repositories"] = filter_options["total_repositories"]
        context["total_lists"] = filter_options["total_lists"]
        context["search_eyebrow"] = "GitHub projects from awesome lists"
        context["search_title"] = "Search GitHub projects"
        context["show_catalog_comparison_handoff"] = True
        context["search_seo_title"] = "Search GitHub Projects by Language, License and Activity"
        context["search_description"] = (
            f"Search {filter_options['total_repositories']:,} GitHub projects picked by the "
            f"curators of {filter_options['total_lists']:,} awesome lists. Filter by language, "
            "license, stars and last update, or sort by star growth."
        )
        heading = filter_heading(
            context["params"],
            active_filter_names(context["params"]),
            list(context["repositories"]),
            context["page_obj"].paginator.count,
        )
        if heading:
            context["search_title"] = heading["title"]
            context["search_seo_title"] = f"{heading['title']} · Browse Awesome"
            context["search_description"] = heading["description"]
            context["filter_heading"] = heading
        if not context["repositories"]:
            context.update(
                empty_search_recovery(
                    context["params"],
                    search_url,
                    lambda params: repository_search_queryset(
                        params, include_snapshot_metrics=False
                    ),
                )
            )
            # Matching by meaning always finds something, unless a pasted address was the query.
            context["search_by_meaning_query"] = (
                context["params"].get("q", "").strip()
                if context["params"].get("mode") != "semantic"
                and not github_query(context["params"].get("q", ""))
                else ""
            )
        context["total_repositories_label"] = "Repos indexed"
        context["total_lists_label"] = "Awesome lists tracked"
        context["facets"] = catalog_facets(filter_options)
        context["show_explore"] = (
            search_page == "1" and not (self.request.GET.get("q") or "").strip()
        )
        return context


def random_repository(request):
    """Send the visitor to a random hidden gem so every click is a new tangent."""
    ids = random_repository_pool(visible_repository_queryset())
    repository = (
        visible_repository_queryset().filter(pk=random.choice(ids)).first() if ids else None
    )
    if repository is None:
        return redirect("repos:search")
    response = redirect(repository.get_absolute_url())
    response["Cache-Control"] = "no-store"
    return response


class UserStarredRepositorySearchView(LoginRequiredMixin, ListView):
    template_name = "repos/search.html"
    context_object_name = "repositories"
    paginate_by = 30
    login_url = "account_login"

    def get_profile(self):
        if not hasattr(self, "profile"):
            self.profile, _created = Profile.objects.get_or_create(user=self.request.user)
        return self.profile

    def base_starred_repository_queryset(self):
        # Personal starred search intentionally includes every imported star, including
        # repositories hidden from public catalog search as awesome-list candidates.
        profile = self.get_profile()
        return Repository.objects.filter(starred_by_profiles__profile=profile)

    def starred_repository_queryset(self):
        profile = self.get_profile()
        return self.base_starred_repository_queryset().annotate(
            user_starred_at=Max(
                "starred_by_profiles__starred_at",
                filter=Q(starred_by_profiles__profile=profile),
            )
        )

    def get_queryset(self):
        queryset = repository_search_queryset(
            lens_params(self.request.GET),
            queryset=self.starred_repository_queryset(),
            include_snapshot_metrics=False,
            extra_sort_map={"starred": ("user_starred_at", "desc")},
        )
        return with_repository_like_state(
            annotate_repository_recent_growth_metrics(queryset),
            self.request.user,
        ).prefetch_related(counted_list_items_prefetch())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["repositories"] = attach_repository_sparklines(context["repositories"])
        context["object_list"] = context["repositories"]
        context["page_obj"].object_list = context["repositories"]
        profile = self.get_profile()
        starred_repositories = self.base_starred_repository_queryset()
        search_url = reverse("repos:starred")
        awesome_lists = (
            AwesomeList.objects.filter(
                is_active=True,
                items__repository__starred_by_profiles__profile=profile,
            )
            .annotate(
                repo_count=Count(
                    "items__repository",
                    filter=Q(items__repository__starred_by_profiles__profile=profile),
                    distinct=True,
                )
            )
            .order_by("name")
            .distinct()
        )
        context.update(
            repository_filter_context(
                request=self.request,
                base_queryset=starred_repositories,
                search_url=search_url,
                reset_url=search_url,
                awesome_lists=awesome_lists,
                profile=profile,
                filter_id_prefix="repo-filter",
                sort_labels={"starred": "Recently starred"},
            )
        )
        context["total_repositories"] = profile.starred_repository_links.count()
        context["total_lists"] = awesome_lists.count()
        context["search_eyebrow"] = "Your GitHub stars"
        context["search_title"] = "Search your starred repositories."
        context["search_description"] = (
            "Filter the public repositories imported from your GitHub stars by the same "
            "metadata used across Browse Awesome."
        )
        context["total_repositories_label"] = "Starred repos"
        context["total_lists_label"] = "Matching awesome lists"
        context["is_personal_starred_search"] = True
        return context


class LikedRepositoryListView(LoginRequiredMixin, ListView):
    template_name = "repos/liked.html"
    context_object_name = "repositories"
    paginate_by = 30
    login_url = "account_login"
    sort_labels = {
        "liked": "Recently liked",
        "stars": "Most stars",
        "stars_growth_7d": "Trending",
        "recent": "Recently updated",
        "created": "Newest",
        "awesome": "Most listed",
        "name": "Name",
    }

    def liked_repository_queryset(self):
        # Personal liked search intentionally includes explicit saves even when a
        # repository is hidden from public catalog search.
        return Repository.objects.filter(likes__user=self.request.user).distinct()

    def get_queryset(self):
        sort = (self.request.GET.get("sort") or "").strip()
        liked_queryset = repository_search_queryset(
            self.request.GET,
            queryset=self.liked_repository_queryset(),
        )
        queryset = with_repository_like_state(
            annotate_repository_recent_growth_metrics(liked_queryset),
            self.request.user,
        ).prefetch_related(counted_list_items_prefetch())
        if sort in {"", "liked"}:
            return queryset.order_by("-likes__created_at", "full_name")
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        params = self.request.GET.copy()
        params.pop("page", None)
        context["params"] = params
        context["querystring"] = params.urlencode()
        context["liked_repository_count"] = self.liked_repository_queryset().count()
        context["repositories"] = attach_repository_sparklines(context["repositories"])
        context["page_obj"].object_list = context["repositories"]
        selected_sort = params.get("sort") if params.get("sort") in self.sort_labels else "liked"
        sort_tabs = []
        for key, label in self.sort_labels.items():
            tab_params = params.copy()
            tab_params.pop("sort", None)
            if key != "liked":
                tab_params["sort"] = key
            query = tab_params.urlencode()
            sort_tabs.append(
                {
                    "label": label,
                    "url": f"{self.request.path}?{query}" if query else self.request.path,
                    "active": key == selected_sort,
                }
            )
        context["liked_sort_tabs"] = sort_tabs
        context["headline_metric"] = lens_headline(resolve_lens({}), params)
        if not context["liked_repository_count"]:
            context["suggested_repositories"] = attach_repository_sparklines(
                annotate_repository_recent_growth_metrics(
                    hidden_gem_queryset(visible_repository_queryset())
                ).order_by("-awesome_count", "-stars")[:6]
            )
        return context


class AwesomeListListView(ListView):
    model = AwesomeList
    template_name = "repos/lists.html"
    context_object_name = "awesome_lists"
    paginate_by = 30
    sort_tabs = {
        "stars": "Most starred",
        "indexed": "Biggest",
        "recent": "Recently updated",
        "oldest": "Longest running",
        "name": "A–Z",
    }

    def get_queryset(self):
        return awesome_list_search_queryset(self.request.GET)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        params = self.request.GET.copy()
        params.pop("page", None)
        totals = awesome_list_directory_totals()
        sort_labels = {
            "relevance": "Best match",
            "stars": "Most starred",
            "repos": "README repo count",
            "indexed": "Indexed repos",
            "commits": "Commit count",
            "recent": "Recently pushed",
            "oldest": "Oldest first commit",
            "scanned": "Recently scanned",
            "name": "Name",
        }
        requested_sort = params.get("sort")
        search_query = list_search_text(params)
        best_match_first = sorts_lists_by_relevance({"q": search_query})
        default_sort = "relevance" if best_match_first else "stars"
        if requested_sort in (None, "", "relevance"):
            selected_sort = default_sort
        else:
            selected_sort = requested_sort if requested_sort in sort_labels else "stars"
        selected_sort_label = sort_labels[selected_sort]
        active_filters = []
        if search_query:
            active_filters.append({"label": "Search", "value": search_query})
        if requested_sort and selected_sort != default_sort:
            active_filters.append({"label": "Sort", "value": selected_sort_label})
        min_age_years = params.get("min_age_years")
        if min_age_years and minimum_age_cutoff(params):
            active_filters.append({"label": "History", "value": f"{min_age_years}+ years old"})
        context["awesome_lists"] = attach_list_previews(
            context["awesome_lists"],
            visible_repository_queryset(),
        )
        context["page_obj"].object_list = context["awesome_lists"]
        sort_tabs = []
        tab_labels = self.sort_tabs
        if best_match_first:
            tab_labels = {"relevance": sort_labels["relevance"], **tab_labels}
        for key, label in tab_labels.items():
            tab_params = params.copy()
            tab_params.pop("sort", None)
            if key != default_sort:
                tab_params["sort"] = key
            query = tab_params.urlencode()
            sort_tabs.append(
                {
                    "label": label,
                    "url": f"{self.request.path}?{query}" if query else self.request.path,
                    "active": key == selected_sort,
                }
            )
        context["list_sort_tabs"] = sort_tabs
        context["params"] = params
        context["querystring"] = params.urlencode()
        context["active_list_filters"] = active_filters
        context["active_list_filter_count"] = len(active_filters)
        # List age and sorting describe curators, not the repositories they link to.
        context["empty_list_repository_search_url"] = (
            f"{reverse('repos:search')}?{urlencode({'q': search_query})}" if search_query else None
        )
        context["topic_lists"] = (
            lists_with_topic(
                search_query,
                exclude=context["paginator"].object_list.order_by().values_list("pk", flat=True),
            )
            if search_query and context["page_obj"].number == 1 and not minimum_age_cutoff(params)
            else None
        )
        context["selected_list_sort_label"] = selected_sort_label
        is_unfiltered_first_page = not active_filters and context["page_obj"].number == 1
        context["list_starting_points"] = (
            awesome_list_starting_points() if is_unfiltered_first_page else []
        )
        seo_title, seo_description = awesome_list_directory_meta(
            totals["total_lists"], totals["total_indexed_links"]
        )
        context["directory_seo_title"] = seo_title
        context["directory_seo_description"] = seo_description
        if is_unfiltered_first_page:
            context["schema_json"] = json_ld(
                awesome_list_directory_schema(
                    list(context["awesome_lists"]),
                    title=seo_title,
                    description=seo_description,
                )
            )
        context["total_lists"] = totals["total_lists"]
        context["total_indexed_links"] = totals["total_indexed_links"]
        context["total_readme_repositories"] = totals["total_readme_repositories"]
        context["total_list_stars"] = totals["total_list_stars"]
        context["latest_scan"] = totals["latest_scan"]
        return context


class AwesomeListRequestView(FormView):
    template_name = "repos/request_list.html"
    form_class = AwesomeListRequestForm
    success_url = reverse_lazy("repos:request_list")
    rate_limit_count = AWESOME_LIST_REQUEST_RATE_LIMIT
    rate_limit_window_seconds = AWESOME_LIST_REQUEST_RATE_LIMIT_WINDOW_SECONDS

    def post(self, request, *args, **kwargs):
        cache_key = awesome_list_request_rate_limit_key(request)
        cache.add(cache_key, 0, timeout=self.rate_limit_window_seconds)
        if cache.incr(cache_key) > self.rate_limit_count:
            return HttpResponse("Too many awesome-list requests. Try again later.", status=429)
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        try:
            with transaction.atomic():
                form.save()
        except IntegrityError:
            form.add_error("source_url", "That awesome-list request has already been submitted.")
            return self.form_invalid(form)
        messages.success(
            self.request,
            "Request received. We’ll see if it belongs on the list.",
        )
        return super().form_valid(form)

    def get_success_url(self):
        next_url = self.request.POST.get("next", "")
        if next_url and url_has_allowed_host_and_scheme(
            next_url,
            allowed_hosts={self.request.get_host()},
            require_https=self.request.is_secure(),
        ):
            return next_url

        return super().get_success_url()


class RepositoryDetailView(DetailView):
    model = Repository
    template_name = "repos/detail.html"
    context_object_name = "repository"

    def render_to_response(self, context, **response_kwargs):
        response = super().render_to_response(context, **response_kwargs)
        # Keep catalog details available to visitors and crawlers, but out of Search.
        response.headers["X-Robots-Tag"] = "noindex, follow"
        return response

    def get_object(self, queryset=None):
        full_name = f"{self.kwargs['owner']}/{self.kwargs['name']}"
        queryset = Repository.objects.prefetch_related(counted_list_items_prefetch())
        queryset = annotate_repository_recent_growth_metrics(queryset)
        queryset = with_repository_like_state(queryset, self.request.user)
        return get_object_or_404(queryset, full_name=full_name)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        awesome_list_items = list(self.object.awesome_items.all())
        dependency_files = _repository_dependency_files(self.object)
        visible_dependency_files = _repository_visible_dependency_files(dependency_files)
        performance = repository_performance_summary(self.object)
        context["awesome_list_items"] = awesome_list_items
        context["repository_dependency_files"] = dependency_files
        context["repository_visible_dependency_files"] = visible_dependency_files
        context["repository_hidden_dependency_file_count"] = max(
            len(dependency_files) - len(visible_dependency_files),
            0,
        )
        context["repository_detail_summary"] = _repository_detail_summary(
            self.object,
            awesome_list_items,
            dependency_files,
        )
        context["performance"] = performance
        if performance["has_history"]:
            context["repository_history_chart_data"] = repository_history_chart_data(self.object)
        context["similar_repositories"] = similar_repositories_for_repository(self.object)
        context["readme_preview_html"] = render_readme_preview(self.object)
        context["more_from_owner"] = more_from_owner(self.object, visible_repository_queryset())
        self.object.awesome_count = len(awesome_list_items)
        context["best_guides"] = best_pages_for_repository(self.object.full_name)
        context["ai_development_signal_summary"] = _ai_development_signal_summary(self.object)
        context["repository_file_starting_points"] = repository_file_starting_points(
            self.object.ai_development_signals
        )
        context["newsletter_issues"] = self.object.newsletter_issues.filter(
            published_at__isnull=False,
        )[:5]
        context.update(_repository_newsletter_subscription_context(self.request, self.object))
        return context


class RepositoryUpdatesIndexView(ListView):
    template_name = "repos/newsletter_updates_index.html"
    context_object_name = "repositories"
    paginate_by = 30

    def get_queryset(self):
        published_issues = Q(newsletter_issues__published_at__isnull=False)
        return (
            Repository.objects.filter(published_issues, is_archived=False, is_disabled=False)
            .exclude(is_awesome_list_candidate=True)
            .annotate(
                update_issue_count=Count(
                    "newsletter_issues",
                    filter=published_issues,
                    distinct=True,
                ),
                weekly_update_count=Count(
                    "newsletter_issues",
                    filter=Q(
                        newsletter_issues__published_at__isnull=False,
                        newsletter_issues__cadence=NewsletterCadence.WEEKLY,
                    ),
                    distinct=True,
                ),
                monthly_update_count=Count(
                    "newsletter_issues",
                    filter=Q(
                        newsletter_issues__published_at__isnull=False,
                        newsletter_issues__cadence=NewsletterCadence.MONTHLY,
                    ),
                    distinct=True,
                ),
                update_commit_count=Sum(
                    "newsletter_issues__commit_count",
                    filter=published_issues,
                ),
                latest_update_published_at=Max(
                    "newsletter_issues__published_at",
                    filter=published_issues,
                ),
            )
            .order_by("-latest_update_published_at", "full_name")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        page_obj = context.get("page_obj")
        context["updates_repository_count"] = (
            page_obj.paginator.count if page_obj is not None else 0
        )
        context["updates_meta_description"] = (
            "Browse generated weekly and monthly development updates for open-source "
            "repositories, with RSS feeds and email subscriptions."
        )
        context["latest_issues"] = (
            attach_issue_excerpts(
                RepositoryNewsletterIssue.objects.filter(
                    published_at__isnull=False,
                    repository__is_archived=False,
                    repository__is_disabled=False,
                    repository__is_awesome_list_candidate=False,
                )
                .select_related("repository")
                .order_by("-published_at", "-id")[:8]
            )
            if page_obj is not None and page_obj.number == 1
            else []
        )
        return context


class RepositoryNewsletterIssueListView(ListView):
    template_name = "repos/newsletter_issue_list.html"
    context_object_name = "issues"
    paginate_by = 20

    def dispatch(self, request, *args, **kwargs):
        self.repository = get_object_or_404(
            Repository,
            full_name=f"{kwargs['owner']}/{kwargs['name']}",
        )
        return super().dispatch(request, *args, **kwargs)

    def published_issues(self):
        return self.repository.newsletter_issues.filter(published_at__isnull=False)

    def selected_cadence(self) -> str:
        cadence = (self.request.GET.get("cadence") or "").strip()
        return cadence if cadence in NewsletterCadence.values else ""

    def get_queryset(self):
        issues = self.published_issues()
        cadence = self.selected_cadence()
        return issues.filter(cadence=cadence) if cadence else issues

    def has_published_issues(self) -> bool:
        if not hasattr(self, "_has_published_issues"):
            self._has_published_issues = self.published_issues().exists()
        return self._has_published_issues

    def render_to_response(self, context, **response_kwargs):
        response = super().render_to_response(context, **response_kwargs)
        if not self.has_published_issues() or self.selected_cadence():
            # Every catalog repository has this URL; without a published update it is an
            # empty subscription stub, so keep it usable and crawlable but out of Search.
            # A cadence filter is a view of the same archive, not a page of its own.
            response.headers["X-Robots-Tag"] = "noindex, follow"
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["repository"] = self.repository
        context["newsletter_list_robots"] = (
            "index, follow"
            if self.has_published_issues() and not self.selected_cadence()
            else "noindex, follow"
        )
        context["newsletter_list_meta_description"] = (
            f"{self.repository.full_name} development updates with generated weekly "
            "and monthly commit summaries, RSS feeds, and email subscriptions."
        )
        context["issues"] = attach_issue_excerpts(context["issues"], chars=260)
        context["selected_cadence"] = self.selected_cadence()
        context["cadence_tabs"] = [
            {"label": "All", "value": "", "url": self.request.path},
            *[
                {"label": label, "value": value, "url": f"{self.request.path}?cadence={value}"}
                for value, label in NewsletterCadence.choices
            ],
        ]
        context.update(_repository_newsletter_subscription_context(self.request, self.repository))
        return context


class RepositoryNewsletterIssueDetailView(DetailView):
    model = RepositoryNewsletterIssue
    template_name = "repos/newsletter_issue_detail.html"
    context_object_name = "issue"

    def get_queryset(self):
        return RepositoryNewsletterIssue.objects.filter(
            repository__full_name=f"{self.kwargs['owner']}/{self.kwargs['name']}",
            cadence=self.kwargs["cadence"],
            published_at__isnull=False,
        ).select_related("repository")

    def get_object(self, queryset=None):
        queryset = self.get_queryset() if queryset is None else queryset
        return get_object_or_404(queryset, slug=self.kwargs["slug"])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        issue = self.object
        context["newsletter_issue_meta_description"] = (
            f"Read the {issue.repository.full_name} "
            f"{issue.get_cadence_display().lower()} development update for "
            f"{issue.period_start:%Y-%m-%d} to {issue.period_end:%Y-%m-%d}, "
            f"summarizing {issue.commit_count} commit"
            f"{'' if issue.commit_count == 1 else 's'}."
        )
        context["repository"] = issue.repository
        siblings = RepositoryNewsletterIssue.objects.filter(
            repository=issue.repository,
            cadence=issue.cadence,
            published_at__isnull=False,
        )
        context["previous_issue"] = (
            siblings.filter(period_start__lt=issue.period_start).order_by("-period_start").first()
        )
        context["next_issue"] = (
            siblings.filter(period_start__gt=issue.period_start).order_by("period_start").first()
        )
        context.update(_repository_newsletter_subscription_context(self.request, issue.repository))
        return context


class RepositoryNewsletterFeed(Feed):
    """Links are absolute because the sites framework still names the previous domain."""

    @staticmethod
    def absolute_url(path):
        return f"{settings.SITE_URL.rstrip('/')}{path}"

    def feed_url(self, obj):
        repository, cadence = obj
        return self.absolute_url(
            reverse(
                "repos:newsletter_feed",
                kwargs={"owner": repository.owner, "name": repository.name, "cadence": cadence},
            )
        )

    def get_object(self, request, owner: str, name: str, cadence: str):
        if cadence not in NewsletterCadence.values:
            raise Http404("Unknown newsletter cadence.")
        repository = get_object_or_404(Repository, full_name=f"{owner}/{name}")
        return repository, cadence

    def title(self, obj):
        repository, cadence = obj
        return f"{repository.full_name} {cadence} updates"

    def link(self, obj):
        repository, _cadence = obj
        return self.absolute_url(
            reverse(
                "repos:newsletter_issue_list",
                kwargs={"owner": repository.owner, "name": repository.name},
            )
        )

    def description(self, obj):
        repository, cadence = obj
        return f"Generated {cadence} change updates for {repository.full_name}."

    def items(self, obj):
        repository, cadence = obj
        return repository.newsletter_issues.filter(
            cadence=cadence,
            published_at__isnull=False,
        )[:20]

    def item_title(self, item):
        return item.title

    def item_description(self, item):
        return item.content_html

    def item_link(self, item):
        return self.absolute_url(item.get_absolute_url())

    def item_pubdate(self, item):
        return item.published_at


def newsletter_unsubscribe(request, token: str):
    subscription = get_object_or_404(
        NewsletterSubscription.objects.select_related("repository"),
        unsubscribe_token=token,
    )
    if request.method == "POST":
        unsubscribe_newsletter(subscription)
        messages.success(request, "You have been unsubscribed from this repository newsletter.")
        return redirect(subscription.repository.get_absolute_url())
    return render(
        request,
        "repos/newsletter_unsubscribe.html",
        {"subscription": subscription},
    )


class AwesomeListDetailView(DetailView):
    model = AwesomeList
    template_name = "repos/list_detail.html"
    context_object_name = "awesome_list"

    def get_queryset(self):
        return AwesomeList.objects.filter(is_active=True).annotate(
            indexed_repo_count=visible_awesome_list_item_count()
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        repos = with_repository_like_state(
            annotate_repository_recent_growth_metrics(
                awesome_list_repository_queryset(self.object, lens_params(self.request.GET))
            ),
            self.request.user,
        ).prefetch_related(counted_list_items_prefetch())
        all_list_repos = visible_repository_queryset().filter(
            awesome_items__awesome_list=self.object
        )
        self.object.indexed_repo_count = all_list_repos.count()
        context.update(
            repository_filter_context(
                request=self.request,
                base_queryset=all_list_repos,
                search_url=self.object.get_absolute_url(),
                reset_url=self.object.get_absolute_url(),
                awesome_list=self.object,
                show_list_filter=False,
                search_field_class="md:col-span-2 lg:col-span-1",
                filter_id_prefix="list-repo",
            )
        )
        context["repo_stats"] = all_list_repos.aggregate(
            total_stars=Sum("stars"),
            total_forks=Sum("forks"),
            active_count=Count("id", filter=Q(is_archived=False)),
            archived_count=Count("id", filter=Q(is_archived=True)),
            latest_repo_push=Max("github_pushed_at"),
        )
        context["language_counts"] = (
            all_list_repos.exclude(language="")
            .values("language")
            .annotate(count=Count("id"))
            .order_by("-count", "language")[:12]
        )
        context["language_mix"] = language_mix(
            list(context["language_counts"]),
            all_list_repos.exclude(language="").count(),
        )
        history = awesome_list_history_chart_data(self.object)
        context["awesome_list_history_chart_data"] = history
        # A repo-count line needs at least two scanned captures to say anything.
        context["list_history_has_repo_counts"] = (
            sum(1 for point in history if point.get("repos")) >= 2
        )
        context["page_obj"] = Paginator(repos, 50).get_page(self.request.GET.get("page"))
        context["page_obj"].object_list = attach_repository_sparklines(
            context["page_obj"].object_list
        )
        context["filter_heading"] = filter_heading(
            context["params"],
            active_filter_names(context["params"]),
            list(context["page_obj"].object_list),
            context["page_obj"].paginator.count,
            list_name=self.object.name,
        )
        if not context["page_obj"] and context["filters_applied"]:
            # These params already exclude pagination and both list selectors.
            refinements = urlencode(
                [
                    (name, value)
                    for name, values in context["params"].lists()
                    if name in (*REPOSITORY_FILTER_PARAM_NAMES, "sort")
                    for value in values
                ]
            )
            context.update(
                empty_search_recovery(
                    context["params"],
                    self.object.get_absolute_url(),
                    lambda params: awesome_list_repository_queryset(self.object, params),
                )
            )
            context["search_across_catalog_url"] = f"{reverse('repos:search')}?{refinements}"
        # Editorial intros describe the whole list, so only the canonical, unrefined
        # first page shows them; any query string (filters, sort, page) hides them.
        context["list_intro"] = (
            None
            if self.request.GET
            else get_list_intro(self.object.slug, self.object.repo_full_name)
        )
        context["show_bookmark_discovery"] = (
            self.object.repo_full_name == "awesome-selfhosted/awesome-selfhosted"
            and not repository_filters_applied(self.request.GET, include_sort=True)
            and self.request.GET.get("page", "1") in ("", "1")
        )
        context["best_guides"] = (
            best_pages_for_list(self.object.slug)
            if not repository_filters_applied(self.request.GET, include_sort=True)
            and self.request.GET.get("page", "1") in ("", "1")
            else ()
        )
        context["show_coding_agent_discovery"] = (
            self.object.repo_full_name == "bradAGI/awesome-cli-coding-agents"
            and not repository_filters_applied(self.request.GET, include_sort=True)
            and self.request.GET.get("page", "1") in ("", "1")
        )
        context["show_chatgpt_discovery"] = (
            self.object.repo_full_name == "taishi-i/awesome-ChatGPT-repositories"
            and not repository_filters_applied(self.request.GET, include_sort=True)
            and self.request.GET.get("page", "1") in ("", "1")
        )
        context["show_django_discovery"] = (
            self.object.repo_full_name == "wsvincent/awesome-django"
            and not self.object.is_archived
            and not self.object.is_disabled
            and not repository_filters_applied(self.request.GET, include_sort=True)
            and self.request.GET.get("page", "1") in ("", "1")
        )
        context["python_cli_comparison"] = (
            python_cli_comparison(all_list_repos)
            if self.object.repo_full_name == "vinta/awesome-python"
            and not self.object.is_archived
            and not self.object.is_disabled
            and not repository_filters_applied(self.request.GET, include_sort=True)
            and self.request.GET.get("page", "1") in ("", "1")
            else None
        )
        return context
