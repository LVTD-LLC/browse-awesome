"""Contracts for the public comparison's boundaries, evidence and index posture."""

import json
import re
from unittest.mock import Mock

import pytest
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.html import strip_tags

from apps.repos.comparison import (
    EXAMPLE_IDENTITIES,
    MAX_SOURCE_PREVIEW,
    comparison_columns,
    parse_repository_identity,
)
from apps.repos.models import (
    AwesomeList,
    AwesomeListItem,
    Repository,
    RepositoryLike,
    UserStarredRepository,
)
from awesome_repos.sitemaps import StaticViewSitemap


@pytest.mark.parametrize(
    ("value", "identity"),
    [
        ("  PSF/Requests  ", "psf/requests"),
        ("https://github.com/Encode/HTTPX/", "encode/httpx"),
        ("a/b.c_d-e", "a/b.c_d-e"),
        (f"{'a' * 39}/{'b' * 100}", f"{'a' * 39}/{'b' * 100}"),
    ],
)
def test_exact_identity_normalization(value, identity):
    assert parse_repository_identity(value) == identity


@pytest.mark.parametrize(
    "value",
    [
        "",
        " ",
        "owner",
        "owner/repo/issues",
        "owner/repo?x=y",
        "owner/repo#readme",
        "http://github.com/owner/repo",
        "https://github.com.evil/owner/repo",
        "https://user@github.com/owner/repo",
        "https://github.com:443/owner/repo",
        "https://127.0.0.1/owner/repo",
        "https://github.com/owner/repo?tab=readme",
        "https://github.com/owner/repo//",
        "https://github.com/owner/%72epo",
        "owner/..",
        "owner/.",
        "owner/répo",
        "owner/repo\nother/repo",
        "a--b/repo",
        f"{'a' * 40}/repo",
        f"a/{'b' * 101}",
        "a" * 10_000,
    ],
)
def test_invalid_identity_is_rejected(value):
    with pytest.raises(ValueError):
        parse_repository_identity(value)


@pytest.fixture
def catalog(db):
    repositories = []
    for identity in EXAMPLE_IDENTITIES:
        owner, name = identity.split("/")
        repositories.append(
            Repository.objects.create(
                full_name=identity,
                owner=owner,
                name=name,
                url=f"https://github.com/{identity}",
                language="Python",
                stars=123,
                last_synced_at=timezone.now(),
            )
        )
    return repositories


@pytest.mark.django_db
def test_base_has_real_guarded_demo_and_indexable_schema(client, catalog, settings):
    settings.SITE_URL = "https://browseawesome.com"
    response = client.get(reverse("compare_repositories"))
    html = response.content.decode()
    assert response.status_code == 200
    assert '<meta name="robots" content="index, follow"' in html
    assert (
        '<link rel="canonical" href="https://browseawesome.com/tools/compare-github-repositories/"'
        in html
    )
    assert 'value="psf/requests"' in html and 'value="encode/httpx"' in html
    assert "Example comparison" in html
    assert 'data-comparison-state="example"' in html
    assert "not interchangeable recommendations" in html
    assert "X-Robots-Tag" not in response.headers
    schema = json.loads(
        re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1]
    )
    application, breadcrumbs = schema["@graph"]
    assert application["@type"] == "WebApplication"
    assert application["offers"]["price"] == "0"
    assert [item["item"] for item in breadcrumbs["itemListElement"]] == [
        "https://browseawesome.com/",
        "https://browseawesome.com/tools/",
        "https://browseawesome.com/tools/compare-github-repositories/",
    ]
    assert html.count("<h1") == 1
    tracked = client.get(reverse("compare_repositories"), {"utm_source": "reference"})
    assert "Example comparison" in tracked.content.decode()
    assert 'role="alert"' not in tracked.content.decode()
    assert tracked.headers["X-Robots-Tag"] == "noindex, follow"


@pytest.mark.django_db
def test_missing_example_is_not_fabricated_and_valid_missing_stays_unobserved(client):
    base = client.get(reverse("compare_repositories"))
    assert "demonstration pair is not fully available" in base.content.decode()
    result = client.get(
        reverse("compare_repositories"), {"first": "missing/one", "second": "missing/two"}
    )
    html = result.content.decode()
    assert html.count("Not observed in the public repository catalog.") == 2
    assert 'href="#id_first"' in html and 'href="#id_second"' in html
    assert html.count('data-discovery-action="comparison_missing_search"') == 2
    assert 'value="missing/one"' in html and 'value="missing/two"' in html
    assert 'data-comparison-state="unobserved"' in html
    assert 'href="https://github.com/missing/' not in html
    assert result.headers["X-Robots-Tag"] == "noindex, follow"


@pytest.mark.django_db
def test_results_are_noindex_and_unknown_is_not_zero_or_maintenance(client, catalog):
    first, second = catalog
    first.last_synced_at = None
    first.stars = 0
    first.save()
    second.is_archived = True
    second.save()
    response = client.get(
        reverse("compare_repositories"),
        {"first": "PSF/Requests", "second": "https://github.com/encode/httpx/"},
    )
    html = response.content.decode()
    assert response.status_code == 200
    assert response.headers["X-Robots-Tag"] == "noindex, follow"
    assert '<meta name="robots" content="noindex, follow"' in html
    assert "?first=" not in re.search(r'<link rel="canonical"[^>]+>', html)[0]
    assert "Not recorded — metadata not checked" in html
    assert re.search(r"Stored stars</dt>\s*<dd[^>]*>\s*Not checked\s*</dd>", html)
    assert "Yes, at last metadata sync" in html
    assert "No stack observation shown; not proof of absence." in html
    assert "Actively maintained" not in html
    assert 'data-comparison-state="compared"' in html
    assert 'href="#comparison-next-check"' in html
    assert 'data-discovery-action="comparison_missing_search"' not in html


@pytest.mark.django_db
def test_detail_handoff_prepares_one_choice_without_claiming_a_comparison(client, catalog):
    detail = client.get(catalog[0].get_absolute_url())
    assert detail.status_code == 200
    detail_html = detail.content.decode()
    assert f'href="{reverse("compare_repositories")}?' not in detail_html
    assert '<input type="hidden" name="first" value="psf/requests" />' in detail_html
    response = client.get(reverse("compare_repositories"), {"first": "PSF/Requests"})
    html = response.content.decode()
    assert 'value="psf/requests"' in html and 'id="id_second"' in html
    assert 'data-comparison-state="prepared"' in html
    assert "Your first repository identity is entered" in html
    assert 'role="alert"' not in html
    assert "Example comparison" not in html and "Catalog comparison" not in html
    assert "demonstration pair is not fully available" not in html
    assert response.headers["X-Robots-Tag"] == "noindex, follow"
    # An empty form submission is not a contextual handoff.
    submitted = client.get(reverse("compare_repositories"), {"first": "psf/requests", "second": ""})
    assert 'data-comparison-state="invalid"' in submitted.content.decode()
    assert 'role="alert"' in submitted.content.decode()


@pytest.mark.django_db
def test_visibility_and_source_preview_follow_public_catalog(catalog, django_assert_num_queries):
    first, second = catalog
    first.is_awesome_list_candidate = True
    first.save()
    for number in range(MAX_SOURCE_PREVIEW + 2):
        source = AwesomeList.objects.create(
            name=f"Source {number:02}",
            slug=f"source-{number}",
            source_url=f"https://github.com/lists/list-{number}",
        )
        AwesomeListItem.objects.create(repository=second, awesome_list=source)
    disabled = AwesomeList.objects.create(
        name="Disabled",
        slug="disabled",
        source_url="https://github.com/lists/disabled",
        is_disabled=True,
    )
    AwesomeListItem.objects.create(repository=second, awesome_list=disabled)
    # One bounded repository lookup plus one bounded source lookup for the match.
    with django_assert_num_queries(2):
        columns = comparison_columns(EXAMPLE_IDENTITIES)
    assert columns[0]["repository"] is None
    assert len(columns[1]["sources"]) == MAX_SOURCE_PREVIEW
    assert columns[1]["has_more_sources"]
    assert all(item.awesome_list.name != "Disabled" for item in columns[1]["sources"])


@pytest.mark.django_db
def test_active_list_source_repository_is_not_a_comparison_candidate(catalog):
    AwesomeList.objects.create(
        name="Source",
        slug="source",
        source_url="https://github.com/psf/requests",
        repo_full_name="psf/requests",
    )
    assert comparison_columns(EXAMPLE_IDENTITIES)[0]["repository"] is None


@pytest.mark.django_db
@pytest.mark.parametrize(
    "params",
    [
        {"first": "", "second": ""},
        {"first": "PSF/Requests", "second": "psf/requests"},
        {"first": "<script>alert(1)</script>", "second": "encode/httpx"},
        {"first": "x" * 10_000, "second": "encode/httpx"},
        {"first": ["psf/requests", "other/repo"], "second": "encode/httpx"},
        {"first": ["psf/requests", "other/repo"]},
        {"first": "<script>alert(1)</script>"},
    ],
)
def test_bad_input_has_neutral_errors_without_catalog_lookup(client, params, monkeypatch):
    lookup = Mock()
    monkeypatch.setattr("apps.pages.tools.comparison_columns", lookup)
    response = client.get(reverse("compare_repositories"), params)
    html = response.content.decode()
    assert response.status_code == 200
    assert response.headers["X-Robots-Tag"] == "noindex, follow"
    assert 'role="alert"' in html
    assert "<script>alert(1)</script>" not in html
    assert "x" * 256 not in html
    lookup.assert_not_called()


@pytest.mark.django_db
def test_comparison_does_not_mutate_catalog_and_refuses_post(client, catalog):
    before = list(Repository.objects.values())
    assert (
        client.post(
            reverse("compare_repositories"), {"first": "psf/requests", "second": "encode/httpx"}
        ).status_code
        == 405
    )
    client.get(reverse("compare_repositories"), {"first": "psf/requests", "second": "encode/httpx"})
    assert list(Repository.objects.values()) == before


def test_tools_are_discoverable_with_actual_edit_date():
    sitemap = StaticViewSitemap()
    for name in ("tools", "compare_repositories"):
        assert name in sitemap.items()
        assert sitemap.location(name) == reverse(name)
        expected = "2026-11-16" if name == "compare_repositories" else "2026-12-25"
        assert sitemap.lastmod(name).date().isoformat() == expected


def test_methodology_meets_content_and_accessible_diagram_contract():
    html = render_to_string("pages/partials/comparison_methodology.html")
    words = strip_tags(html).split()
    assert 600 <= len(words) <= 1200
    assert 'role="img"' in html
    assert '<title id="compare-repositories-flow-title">' in html
    assert '<desc id="compare-repositories-flow-desc">' in html
    assert "currentColor" in html
    for path in (
        "/blog/github-star-growth/",
        "/blog/how-to-shortlist-github-repositories/",
        "/blog/filter-github-repositories-by-license/",
        "/blog/find-django-github-projects/",
        "/blog/verify-django-history-write-paths/",
        "/repos/",
        "/lists/",
    ):
        assert f'href="{path}"' in html
    assert "in-memory SQLite" in html
    assert "not findings about the repositories entered above" in html
    assert 'id="comparison-next-check"' in html


@pytest.mark.django_db
def test_public_result_handoff_retains_only_candidate_identity(client, catalog):
    # Filtering a shortlist must not copy its query or requirements to the tool.
    response = client.get(reverse("repos:search"), {"q": "requests", "language": "Python"})
    html = response.content.decode()
    assert response.status_code == 200
    assert html.count('data-discovery-action="catalog_repository_compare"') == 1
    destination = reverse("compare_repositories") + "?first=psf/requests"
    assert f'href="{reverse("compare_repositories")}?' not in html
    assert f'action="{reverse("compare_repositories")}"' in html
    assert '<input type="hidden" name="first" value="psf/requests" />' in html
    assert 'aria-label="Compare psf/requests with another repository"' in html
    prepared = client.get(destination)
    assert 'data-comparison-state="prepared"' in prepared.content.decode()
    assert prepared.headers["X-Robots-Tag"] == "noindex, follow"
    # Empty results cannot offer a candidate-specific action.
    empty = client.get(reverse("repos:search"), {"q": "no-match-20261107"})
    assert 'data-discovery-action="catalog_repository_compare"' not in empty.content.decode()


@pytest.mark.django_db
def test_personal_collections_do_not_get_catalog_comparison_handoff(
    auth_client, user, profile, catalog
):
    repository = catalog[0]
    UserStarredRepository.objects.create(profile=profile, repository=repository)
    RepositoryLike.objects.create(user=user, repository=repository)
    for route in ("repos:starred", "repos:liked"):
        response = auth_client.get(reverse(route))
        html = response.content.decode()
        assert response.status_code == 200 and repository.full_name in html
        assert 'data-discovery-action="catalog_repository_compare"' not in html
        assert "Compare with another" not in html
