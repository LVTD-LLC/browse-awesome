"""Public hidden-gems page: under-3,000-star repositories that several awesome lists include."""

from django.conf import settings
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_safe

from apps.blog.services import json_ld
from apps.repos.explore import (
    HIDDEN_GEM_ACTIVE_DAYS,
    HIDDEN_GEM_MAX_STARS,
    HIDDEN_GEM_MIN_STARS,
)
from apps.repos.hidden_gems import HIDDEN_GEMS_PER_TOPIC, hidden_gem_page


def _hidden_gems_schema(page):
    origin = settings.SITE_URL.rstrip("/")
    url = origin + reverse("hidden_gems")
    repositories = [repo for topic in page["topics"] for repo in topic["repositories"]]
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": "GitHub hidden gems by topic",
                "url": url,
                "description": (
                    "Active GitHub repositories with 3,000 stars or fewer that at least two "
                    "awesome lists include, grouped by topic."
                ),
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(repositories),
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": position,
                            "name": repo["full_name"],
                            "url": repo["url"],
                        }
                        for position, repo in enumerate(repositories, start=1)
                    ],
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": origin + "/"},
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "Repositories",
                        "item": origin + reverse("repos:search"),
                    },
                    {"@type": "ListItem", "position": 3, "name": "Hidden gems", "item": url},
                ],
            },
        ],
    }


@require_safe
def hidden_gems(request):
    page = hidden_gem_page()
    return render(
        request,
        "pages/hidden_gems.html",
        {
            "topics": page["topics"],
            "total": page["total"],
            "per_topic": HIDDEN_GEMS_PER_TOPIC,
            "min_stars": HIDDEN_GEM_MIN_STARS,
            "max_stars": HIDDEN_GEM_MAX_STARS,
            "active_days": HIDDEN_GEM_ACTIVE_DAYS,
            "canonical_path": reverse("hidden_gems"),
            "schema_json": json_ld(_hidden_gems_schema(page)),
        },
    )
