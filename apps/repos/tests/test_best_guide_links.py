import os
from pathlib import Path

import pytest
from django.urls import reverse

from apps.blog.services import best_pages_for_list, best_pages_for_repository, list_best_pages
from apps.repos.models import AwesomeList, AwesomeListItem, Repository

GUIDE = """---
title: "Best example agents"
description: Example agents picked from a catalog list.
published_at: 2026-12-06T11:00:00+03:00
edition: November 2026
featured_repositories:
  - Example/Agent
---

The pool is every repository on [Example Agents](/lists/example-agents/), checked against
the [catalog](/repos/?list=example-agents).

## Example/Agent

[Example/Agent](https://github.com/Example/Agent) runs tasks.
"""


@pytest.fixture
def best_pages_dir(tmp_path, settings):
    settings.BEST_PAGES_DIR = tmp_path
    (tmp_path / "best-example-agents.md").write_text(GUIDE, encoding="utf-8")
    return tmp_path


def _list_with_repository():
    awesome_list = AwesomeList.objects.create(
        name="Example Agents",
        slug="example-agents",
        source_url="https://github.com/example/awesome-agents",
        repo_full_name="example/awesome-agents",
    )
    repository = Repository.objects.create(
        full_name="Example/Agent",
        owner="Example",
        name="Agent",
        url="https://github.com/Example/Agent",
        description="Runs tasks",
    )
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    return awesome_list, repository


def test_index_maps_linked_lists_and_featured_repositories(best_pages_dir):
    assert [page.slug for page in best_pages_for_list("example-agents")] == ["best-example-agents"]
    assert best_pages_for_list("example") == ()
    assert [page.slug for page in best_pages_for_repository("example/agent")] == [
        "best-example-agents"
    ]
    assert best_pages_for_repository("example/other") == ()


def test_index_refreshes_when_a_guide_changes(best_pages_dir):
    assert best_pages_for_list("other-list") == ()
    guide = best_pages_dir / "best-example-agents.md"
    guide.write_text(
        GUIDE.replace("/lists/example-agents/)", "/lists/other-list/)"), encoding="utf-8"
    )
    # Guarantee a new modification time even on coarse filesystem clocks.
    stat = guide.stat()
    os.utime(guide, ns=(stat.st_atime_ns, stat.st_mtime_ns + 1_000_000_000))

    assert [page.slug for page in best_pages_for_list("other-list")] == ["best-example-agents"]
    assert best_pages_for_list("example-agents") == ()


@pytest.mark.django_db
def test_list_page_links_guides_built_from_it(client, best_pages_dir):
    awesome_list, _repository = _list_with_repository()

    response = client.get(awesome_list.get_absolute_url())
    content = response.content.decode()

    assert response.status_code == 200
    assert "Guides built from this list" in content
    assert 'href="/best/best-example-agents/"' in content
    assert 'data-discovery-action="list_best_guide"' in content
    assert "Data: November 2026" in content

    filtered = client.get(awesome_list.get_absolute_url(), {"q": "agent"})
    assert "Guides built from this list" not in filtered.content.decode()


@pytest.mark.django_db
def test_list_page_without_guides_omits_section(client, best_pages_dir):
    awesome_list = AwesomeList.objects.create(
        name="Unrelated",
        slug="unrelated",
        source_url="https://github.com/example/unrelated",
        repo_full_name="example/unrelated",
    )

    response = client.get(awesome_list.get_absolute_url())

    assert response.status_code == 200
    assert "Guides built from this list" not in response.content.decode()


@pytest.mark.django_db
def test_repository_page_links_guides_that_feature_it(client, best_pages_dir):
    _awesome_list, repository = _list_with_repository()

    response = client.get(
        reverse("repos:repo_detail", kwargs={"owner": repository.owner, "name": repository.name})
    )
    content = response.content.decode()

    assert response.status_code == 200
    assert "Featured in Browse Awesome guides" in content
    assert 'href="/best/best-example-agents/"' in content
    assert 'data-discovery-action="repository_best_guide"' in content


def test_published_guides_link_to_real_catalog_lists():
    guides = list_best_pages()
    assert guides, "expected the published /best/ guides"
    for guide in guides:
        assert guide.featured_repositories, guide.slug
    linked = {slug for guide in guides for slug in _linked_list_slugs(guide.source_path)}
    assert "awesome-opensource-ai" in linked
    assert all(best_pages_for_list(slug) for slug in linked)


def _linked_list_slugs(path: Path) -> set[str]:
    from apps.blog.services import BEST_PAGE_LIST_LINK_PATTERN

    return set(BEST_PAGE_LIST_LINK_PATTERN.findall(path.read_text(encoding="utf-8")))
