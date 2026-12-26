"""Contracts for the public hidden-gems page: who qualifies, grouping, links and index posture."""

import json
import re
from datetime import timedelta

import pytest
from django.core.cache import cache
from django.urls import reverse
from django.utils import timezone

from apps.repos.hidden_gems import (
    GEM_TOPICS,
    HIDDEN_GEMS_PER_TOPIC,
    gem_topic_key,
    hidden_gem_page,
)
from apps.repos.list_mentions import UNCOUNTED_LIST_SOURCES
from apps.repos.models import AwesomeList, AwesomeListItem, Repository
from awesome_repos.sitemaps import StaticViewSitemap


@pytest.fixture(autouse=True)
def clear_cache():
    cache.clear()
    yield
    cache.clear()


def make_list(slug, *, source=None, full_name=None, **fields):
    source = source or f"example/{slug}"
    return AwesomeList.objects.create(
        name=slug.replace("-", " ").title(),
        slug=slug,
        source_url=f"https://github.com/{source}",
        repo_full_name=full_name or source,
        **fields,
    )


def make_repository(full_name, *lists, **fields):
    owner, name = full_name.split("/")
    fields.setdefault("stars", 500)
    fields.setdefault("description", f"{name} description")
    fields.setdefault("github_pushed_at", timezone.now() - timedelta(days=3))
    repository = Repository.objects.create(
        full_name=full_name,
        owner=owner,
        name=name,
        url=f"https://github.com/{full_name}",
        **fields,
    )
    for awesome_list in lists:
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    return repository


@pytest.fixture
def lists(db):
    return {
        slug: make_list(slug)
        for slug in ("awesome-cli-apps", "awesome-tuis", "awesome-rust", "awesome-agents")
    }


def names(page, key):
    for topic in page["topics"]:
        if topic["key"] == key:
            return [repo["full_name"] for repo in topic["repositories"]]
    return []


def test_each_list_belongs_to_one_topic():
    slugs = [slug for topic in GEM_TOPICS for slug in topic.lists]
    assert len(slugs) == len(set(slugs))


def test_topic_is_the_majority_of_lists_unless_an_ai_list_is_present():
    assert gem_topic_key(["awesome-cli-apps", "awesome-tuis", "awesome-mac"]) == "terminal"
    assert gem_topic_key(["awesome-cli-apps", "awesome-tuis", "awesome-agents"]) == "ai"
    assert gem_topic_key(["awesome-tuis", "awesome-selfhosted"]) == "self-hosted"
    assert gem_topic_key(["awesome-vue", "awesome-ops", "awesome-db-tools"]) == "databases"
    assert gem_topic_key(["awesome-rust"]) is None


def test_only_active_small_repositories_on_two_lists_qualify(lists):
    pair = (lists["awesome-cli-apps"], lists["awesome-tuis"])
    for index in range(3):
        make_repository(f"good/tool-{index}", *pair, stars=100 + index)
    make_repository("good/three-lists", *pair, lists["awesome-rust"], stars=60)
    make_repository("one/list", pair[0])
    make_repository("too/famous", *pair, stars=3001)
    make_repository("too/small", *pair, stars=49)
    make_repository("gone/quiet", *pair, github_pushed_at=timezone.now() - timedelta(days=181))
    make_repository("gone/archived", *pair, is_archived=True)

    page = hidden_gem_page()

    assert page["total"] == 4
    assert names(page, "terminal") == [
        "good/three-lists",
        "good/tool-2",
        "good/tool-1",
        "good/tool-0",
    ]


@pytest.mark.parametrize("source", UNCOUNTED_LIST_SOURCES)
def test_copies_and_repurposed_lists_are_not_a_second_opinion(lists, source):
    uncounted = make_list("uncounted", source=source.lower())
    inactive = make_list("inactive", is_active=False)
    for index in range(3):
        make_repository(f"only/one-{index}", lists["awesome-tuis"], uncounted, inactive)

    assert hidden_gem_page() == {"total": 0, "topics": []}


def test_uncounted_list_stays_uncounted_after_a_github_rename(lists):
    renamed = make_list("renamed", source=UNCOUNTED_LIST_SOURCES[0], full_name="new-owner/new-name")
    for index in range(3):
        make_repository(f"only/one-{index}", lists["awesome-tuis"], renamed)

    assert hidden_gem_page()["total"] == 0


def test_topics_are_capped_and_thin_topics_are_hidden(lists):
    pair = (lists["awesome-cli-apps"], lists["awesome-tuis"])
    for index in range(HIDDEN_GEMS_PER_TOPIC + 2):
        make_repository(f"many/tool-{index}", *pair)
    make_repository("lone/agent", lists["awesome-agents"], lists["awesome-rust"])

    page = hidden_gem_page()

    assert [topic["key"] for topic in page["topics"]] == ["terminal"]
    assert len(names(page, "terminal")) == HIDDEN_GEMS_PER_TOPIC
    assert page["total"] == HIDDEN_GEMS_PER_TOPIC + 3


def test_page_is_indexable_and_links_repositories_and_lists(client, lists, settings):
    settings.SITE_URL = "https://browseawesome.com"
    pair = (lists["awesome-cli-apps"], lists["awesome-tuis"])
    for index in range(3):
        make_repository(f"good/tool-{index}", *pair, description="</script><b>Tool</b>")

    response = client.get(reverse("hidden_gems"))
    html = response.content.decode()

    assert response.status_code == 200
    assert "X-Robots-Tag" not in response.headers
    assert '<meta name="robots" content="index, follow" />' in html
    assert '<link rel="canonical" href="https://browseawesome.com/hidden-gems/" />' in html
    assert html.count("<h1") == 1
    assert 'href="/repos/good/tool-0/"' in html
    assert 'href="/lists/awesome-tuis/"' in html
    assert "<b>Tool</b>" not in html
    schema = json.loads(re.search(r'ld\+json">(.*?)</script>', html, re.S).group(1))
    items = schema["@graph"][0]["mainEntity"]
    assert items["numberOfItems"] == 3
    assert items["itemListElement"][0]["url"] == "https://github.com/good/tool-0"


def test_empty_catalog_still_renders(client, db):
    html = client.get(reverse("hidden_gems")).content.decode()
    assert "No repositories qualify right now." in html


def test_cached_page_runs_no_catalog_queries(client, lists, django_assert_max_num_queries):
    client.get(reverse("hidden_gems"))
    with django_assert_max_num_queries(3):
        hidden_gem_page()
        client.get(reverse("hidden_gems"))


def test_page_is_linked_from_tools_search_and_footer(client, db):
    link = f'href="{reverse("hidden_gems")}"'
    assert client.get(reverse("tools")).content.decode().count(link) == 2
    assert client.get(reverse("repos:search")).content.decode().count(link) == 2
    assert link in client.get(reverse("landing")).content.decode()


def test_page_is_in_sitemap_with_edit_date():
    sitemap = StaticViewSitemap()
    assert "hidden_gems" in sitemap.items()
    assert sitemap.lastmod("hidden_gems").date().isoformat() == "2026-12-23"
