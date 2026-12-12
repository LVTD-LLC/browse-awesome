"""Editorial starting points backed by active catalog records, not fixed URLs."""

from datetime import UTC, datetime
from urllib.parse import urlencode

from django.conf import settings
from django.urls import reverse

from apps.repos.models import AwesomeList
from apps.repos.services import REPOSITORY_BASENAME_FILE_FILTERS, REPOSITORY_HAS_FILE_FILTER_OPTIONS

REPOSITORY_FILE_DISCOVERY_UPDATED_AT = datetime(2026, 10, 19, 22, 20, tzinfo=UTC)


def python_cli_comparison(repositories):
    """Offer a same-task pair only while both public list members are available."""
    identities = ("pallets/click", "fastapi/typer")
    available = {
        repository.full_name: repository
        for repository in repositories.filter(
            full_name__in=(*identities, "google/python-fire"), is_archived=False, is_disabled=False
        )
    }
    if not all(identity in available for identity in identities):
        return None
    return {
        "click": available[identities[0]],
        "typer": available[identities[1]],
        "fire": available.get("google/python-fire"),
        "url": f"{reverse('compare_repositories')}?"
        + urlencode({"first": identities[0], "second": identities[1]}),
    }


def repository_discovery_files(signals):
    """Use the catalog's exact-path and basename matching rules."""
    if not isinstance(signals, list):
        return []
    paths = {
        str(signal.get("path") or "").lower()
        for signal in signals or []
        if isinstance(signal, dict) and signal.get("kind", "file") == "file"
    }
    return [
        file_path
        for file_path in REPOSITORY_HAS_FILE_FILTER_OPTIONS
        if any(
            path == file_path.lower()
            or (
                file_path.lower() in REPOSITORY_BASENAME_FILE_FILTERS
                and path.endswith(f"/{file_path.lower()}")
            )
            for path in paths
        )
    ]


def repository_file_starting_points(signals):
    """Link only supported, observed file filters; never imply instruction quality."""
    return [
        {
            "label": file_path,
            "url": f"{reverse('repos:search')}?{urlencode({'has_file': file_path})}",
        }
        for file_path in repository_discovery_files(signals)
    ]


LIST_STARTING_POINTS = (
    (
        "awesome-selfhosted/awesome-selfhosted",
        "Run your own services",
        "Explore self-hosted applications, then check deployment needs and licenses upstream.",
    ),
    (
        "vinta/awesome-python",
        "Build with Python",
        "Find Python libraries and tools, then narrow the list to your task and stack.",
    ),
    (
        "agarrharr/awesome-cli-apps",
        "Work in the terminal",
        "Browse command-line apps, then check platform support and installation instructions.",
    ),
    (
        "bradAGI/awesome-cli-coding-agents",
        "Find CLI coding agents",
        "Explore coding agents and harnesses, then check permissions "
        "and platform support upstream.",
    ),
    (
        "public-apis/public-apis",
        "Explore API resources",
        "Browse GitHub-linked resources. The upstream list also covers APIs outside this catalog.",
    ),
)


def awesome_list_starting_points():
    lists_by_source = {
        item.repo_full_name: item
        for item in AwesomeList.objects.filter(
            repo_full_name__in=[source for source, _, _ in LIST_STARTING_POINTS],
            is_active=True,
            is_archived=False,
            is_disabled=False,
        ).only("repo_full_name", "name", "slug")
    }
    return [
        {"title": title, "description": description, "awesome_list": lists_by_source[source]}
        for source, title, description in LIST_STARTING_POINTS
        if source in lists_by_source
    ]


def repository_stack_starting_points(stack_options):
    """Offer a few supported filters only when the public catalog has matches."""
    available = {option["name"] for option in stack_options if option["count"] > 0}
    return [
        {
            "label": label,
            "url": f"{reverse('repos:search')}?{urlencode({'stack': slug})}",
            "action": f"stack_search_{slug}",
        }
        for slug, label in (("django", "Django"), ("fastapi", "FastAPI"), ("nextjs", "Next.js"))
        if slug in available
    ]


AWESOME_LIST_DIRECTORY_FALLBACK_TITLE = "Awesome Lists Directory · Browse Awesome"
AWESOME_LIST_DIRECTORY_FALLBACK_DESCRIPTION = (
    "Browse tracked GitHub awesome lists by stars, repository coverage, commit activity, "
    "and scan freshness."
)


def awesome_list_directory_meta(total_lists, total_indexed_links):
    """Search snippet for /lists/ built from live catalog totals, never fixed numbers."""
    if not total_lists:
        return AWESOME_LIST_DIRECTORY_FALLBACK_TITLE, AWESOME_LIST_DIRECTORY_FALLBACK_DESCRIPTION
    title = f"Awesome Lists: Search {total_lists:,} Curated GitHub Lists · Browse Awesome"
    description = (
        f"Search {total_lists:,} GitHub awesome lists in one place. Compare list stars, "
        "README coverage and commit activity"
    )
    if total_indexed_links:
        description += f", then browse {total_indexed_links:,} indexed repository links."
    else:
        description += ", then open a list to filter its repositories."
    return title, description


def awesome_list_directory_schema(awesome_lists, *, title, description):
    """CollectionPage + ItemList for the lists shown on the unfiltered first page."""
    site_url = settings.SITE_URL.rstrip("/")
    return {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title.removesuffix(" · Browse Awesome"),
        "description": description,
        "url": f"{site_url}{reverse('repos:list')}",
        "isPartOf": {"@type": "WebSite", "name": "Browse Awesome", "url": f"{site_url}/"},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(awesome_lists),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": position,
                    "name": awesome_list.name,
                    "url": f"{site_url}{awesome_list.get_absolute_url()}",
                }
                for position, awesome_list in enumerate(awesome_lists, start=1)
            ],
        },
    }
