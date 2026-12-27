"""Contracts for the public similar-repository finder: states, index posture and handoffs."""

import json
import re

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.pages.tools import SIMILAR_EXAMPLE_IDENTITY, SIMILAR_RESULT_LIMIT
from apps.repos.models import (
    REPOSITORY_EMBEDDING_DIMENSIONS,
    AwesomeList,
    AwesomeListItem,
    Repository,
    RepositoryEmbedding,
)
from awesome_repos.sitemaps import StaticViewSitemap

MODEL = "openai/text-embedding-3-small"


def _vector(axis):
    vector = [0.0] * REPOSITORY_EMBEDDING_DIMENSIONS
    vector[axis] = 1.0
    return vector


def _repository(identity, *, stars=10, axis=None, description="A project"):
    owner, name = identity.split("/")
    repository = Repository.objects.create(
        full_name=identity,
        owner=owner,
        name=name,
        url=f"https://github.com/{identity}",
        description=description,
        language="Python",
        stars=stars,
        last_synced_at=timezone.now(),
    )
    if axis is not None:
        RepositoryEmbedding.objects.create(
            repository=repository,
            model=MODEL,
            dimensions=REPOSITORY_EMBEDDING_DIMENSIONS,
            source_text_hash=identity.replace("/", "-").ljust(64, "x")[:64],
            source_text_chars=10,
            embedding=_vector(axis),
            embedded_at=timezone.now(),
        )
    return repository


@pytest.fixture
def catalog(db, settings):
    settings.REPOSITORY_EMBEDDING_MODEL = MODEL
    settings.SITE_URL = "https://browseawesome.com"
    source = _repository(SIMILAR_EXAMPLE_IDENTITY, stars=500, axis=0)
    near = _repository("urllib3/urllib3", stars=50, axis=0, description="HTTP client")
    far = _repository("owner/theme", stars=5000, axis=1, description="Terminal theme")
    lonely = _repository("owner/no-vector", stars=7)
    awesome_list = AwesomeList.objects.create(
        name="Awesome Python",
        slug="awesome-python",
        source_url="https://github.com/vinta/awesome-python",
    )
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=source)
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=near)
    return {"source": source, "near": near, "far": far, "lonely": lonely}


def _state(html):
    return re.search(r'data-similar-state="([a-z]+)"', html)[1]


@pytest.mark.django_db
def test_base_page_is_indexable_with_live_example_and_schema(client, catalog):
    response = client.get(reverse("similar_repositories"))
    html = response.content.decode()
    assert response.status_code == 200
    assert "X-Robots-Tag" not in response.headers
    assert '<meta name="robots" content="index, follow"' in html
    assert (
        '<link rel="canonical" href="https://browseawesome.com/tools/similar-github-repositories/"'
        in html
    )
    assert _state(html) == "example"
    assert html.count("<h1") == 1
    assert "Example: Repositories similar to psf/requests" in html
    assert f'value="{SIMILAR_EXAMPLE_IDENTITY}"' in html
    # Closest first, the source itself excluded.
    assert html.index("urllib3/urllib3") < html.index("owner/theme")
    assert 'href="/repos/psf/requests/"' in html
    schema = json.loads(
        re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1]
    )
    application, breadcrumbs = schema["@graph"]
    assert application["@type"] == "WebApplication"
    assert application["url"] == "https://browseawesome.com/tools/similar-github-repositories/"
    assert application["offers"]["price"] == "0"
    assert breadcrumbs["itemListElement"][-1]["name"] == "Find similar GitHub repositories"


@pytest.mark.django_db
def test_base_page_without_example_data_stays_empty(client, db, settings):
    settings.REPOSITORY_EMBEDDING_MODEL = MODEL
    html = client.get(reverse("similar_repositories")).content.decode()
    assert _state(html) == "empty"
    assert "Repositories similar to" not in html
    assert 'id="similar-github-search"' in html


@pytest.mark.django_db
def test_lookup_by_url_lists_neighbours_with_compare_handoff(client, catalog):
    response = client.get(
        reverse("similar_repositories"), {"repo": "https://github.com/PSF/Requests"}
    )
    html = response.content.decode()
    assert response.status_code == 200
    assert response.headers["X-Robots-Tag"] == "noindex, follow"
    assert '<meta name="robots" content="noindex, follow"' in html
    assert (
        '<link rel="canonical" href="https://browseawesome.com/tools/similar-github-repositories/"'
        in html
    )
    assert _state(html) == "found"
    assert "Repositories similar to psf/requests" in html
    assert html.count('data-discovery-action="similar_tool_result"') == 2
    # A form button, so crawlers cannot follow links into every repository pair.
    assert f'href="{reverse("compare_repositories")}?' not in html
    assert '<input type="hidden" name="first" value="psf/requests" />' in html
    assert '<input type="hidden" name="second" value="urllib3/urllib3" />' in html
    assert 'data-discovery-action="similar_tool_compare"' in html
    assert "owner/no-vector" not in html


@pytest.mark.django_db
def test_indexed_repository_without_embedding_is_unavailable(client, catalog):
    html = client.get(reverse("similar_repositories"), {"repo": "owner/no-vector"}).content.decode()
    assert _state(html) == "unavailable"
    assert "no similarity data yet" in html
    assert 'href="/repos/owner/no-vector/"' in html


@pytest.mark.django_db
def test_missing_repository_is_unobserved_with_search_recovery(client, catalog):
    html = client.get(
        reverse("similar_repositories"), {"repo": "someone/missing-tool"}
    ).content.decode()
    assert _state(html) == "unobserved"
    assert "someone/missing-tool is not in the catalog" in html
    assert f'href="{reverse("repos:search")}?q=missing-tool"' in html
    assert 'data-discovery-action="similar_tool_search"' in html


@pytest.mark.django_db
@pytest.mark.parametrize(
    "params",
    [
        {"repo": ""},
        {"repo": "https://gitlab.com/owner/repo"},
        {"repo": "owner/repo/issues"},
        {"repo": ["psf/requests", "urllib3/urllib3"]},
    ],
)
def test_invalid_lookups_render_errors_without_results(client, catalog, params):
    response = client.get(reverse("similar_repositories"), params)
    html = response.content.decode()
    assert response.status_code == 200
    assert response.headers["X-Robots-Tag"] == "noindex, follow"
    assert _state(html) == "invalid"
    assert 'role="alert"' in html
    assert "Repositories similar to" not in html


@pytest.mark.django_db
@pytest.mark.parametrize("suffix", ["?tab=readme-ov-file", "#readme", "/?tab=readme-ov-file#usage"])
def test_lookup_accepts_urls_copied_from_the_address_bar(client, catalog, suffix):
    html = client.get(
        reverse("similar_repositories"), {"repo": f"https://github.com/psf/requests{suffix}"}
    ).content.decode()
    assert _state(html) == "found"


@pytest.mark.django_db
def test_lookup_is_read_only_and_refuses_post(client, catalog):
    before = list(Repository.objects.values())
    assert client.post(reverse("similar_repositories"), {"repo": "psf/requests"}).status_code == 405
    client.get(reverse("similar_repositories"), {"repo": "psf/requests"})
    assert list(Repository.objects.values()) == before


@pytest.mark.django_db
def test_result_count_is_capped(client, catalog):
    for index in range(SIMILAR_RESULT_LIMIT + 3):
        _repository(f"extra/project-{index}", axis=0)
    html = client.get(reverse("similar_repositories"), {"repo": "psf/requests"}).content.decode()
    assert html.count('data-discovery-action="similar_tool_result"') == SIMILAR_RESULT_LIMIT


@pytest.mark.django_db
def test_tool_is_linked_from_hub_search_and_repository_pages(client, catalog):
    hub = client.get(reverse("tools")).content.decode()
    assert f'href="{reverse("similar_repositories")}"' in hub
    search = client.get(reverse("repos:search")).content.decode()
    assert f'href="{reverse("similar_repositories")}"' in search
    detail = client.get(
        reverse("repos:repo_detail", kwargs={"owner": "psf", "name": "requests"})
    ).content.decode()
    assert 'data-discovery-action="repository_similar_tool"' in detail
    assert f'href="{reverse("similar_repositories")}?' not in detail
    assert f'<form method="get" action="{reverse("similar_repositories")}">' in detail
    assert '<input type="hidden" name="repo" value="psf/requests" />' in detail


def test_tool_is_in_static_sitemap_with_edit_date():
    sitemap = StaticViewSitemap()
    assert "similar_repositories" in sitemap.items()
    assert sitemap.location("similar_repositories") == reverse("similar_repositories")
    assert sitemap.lastmod("similar_repositories").date().isoformat() == "2026-12-10"
