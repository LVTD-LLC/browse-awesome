"""Copied and repurposed lists must not raise a repository's list-mention count anywhere."""

import pytest
from django.core.cache import cache
from django.urls import reverse
from django.utils import timezone

from apps.repos.badges import repository_badge_svg
from apps.repos.comparison import comparison_columns
from apps.repos.explore import hidden_gem_queryset
from apps.repos.list_mentions import UNCOUNTED_LIST_SOURCES
from apps.repos.models import AwesomeList, AwesomeListItem, Repository
from apps.repos.search_services import get_repository_detail_payload, search_repositories_payload
from apps.repos.services import repository_search_queryset

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def clear_cache():
    cache.clear()
    yield
    cache.clear()


def make_list(slug, source, full_name=None):
    return AwesomeList.objects.create(
        name=slug,
        slug=slug,
        source_url=f"https://github.com/{source}",
        repo_full_name=full_name or source,
    )


@pytest.fixture
def repository():
    repository = Repository.objects.create(
        full_name="acme/tool",
        owner="acme",
        name="tool",
        url="https://github.com/acme/tool",
        description="A tool",
        stars=500,
        github_pushed_at=timezone.now(),
    )
    lists = [make_list("real-list", "example/real-list")]
    # One list is matched by its original URL after a rename, one by its current name.
    lists.append(make_list("copy-list", UNCOUNTED_LIST_SOURCES[0].lower(), "new-owner/new-name"))
    lists.append(make_list("former-list", "old/address", UNCOUNTED_LIST_SOURCES[2]))
    for awesome_list in lists:
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    return repository


def test_every_count_skips_uncounted_lists(repository):
    assert repository.awesome_list_count == 1
    assert repository_search_queryset({}).get(pk=repository.pk).awesome_count == 1
    assert not hidden_gem_queryset(Repository.objects.all()).exists()
    assert "appears in 1 awesome list." in repository_badge_svg(repository)


def test_api_count_matches_the_lists_it_returns(repository):
    detail = get_repository_detail_payload(owner="acme", name="tool")
    result = search_repositories_payload()["results"][0]
    for payload in (detail, result):
        payload = payload.get("repository", payload)
        assert payload["awesome_count"] == 1
        assert [entry["slug"] for entry in payload["awesome_lists"]] == ["real-list"]


def test_pages_show_only_counted_lists(client, repository):
    detail = client.get(repository.get_absolute_url())
    assert detail.context["repository_detail_summary"]["awesome_list_count"] == 1
    for response in (detail, client.get(reverse("repos:search"))):
        html = response.content.decode()
        assert 'href="/lists/real-list/"' in html
        assert 'href="/lists/copy-list/"' not in html
        assert 'href="/lists/former-list/"' not in html
    sources = comparison_columns(("acme/tool", "acme/other"))[0]["sources"]
    assert [item.awesome_list.slug for item in sources] == ["real-list"]


def test_repository_only_on_an_uncounted_list_has_zero_mentions(repository):
    repository.awesome_items.filter(awesome_list__slug="real-list").delete()
    assert repository_search_queryset({}).get(pk=repository.pk).awesome_count == 0


def test_uncounted_list_page_still_lists_its_repositories(client, repository):
    response = client.get("/lists/copy-list/")
    assert response.status_code == 200
    assert "acme/tool" in response.content.decode()
