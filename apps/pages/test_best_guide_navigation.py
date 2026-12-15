import pytest
from django.urls import reverse

from apps.blog.services import cached_best_pages

GUIDE = """---
title: "{title}"
description: Example guide built from catalog snapshots.
published_at: 2026-12-06T11:00:00+03:00
edition: November 2026
---

The pool is every repository on [Example Agents](/lists/example-agents/).
"""


@pytest.fixture
def best_pages_dir(tmp_path, settings):
    settings.BEST_PAGES_DIR = tmp_path
    (tmp_path / "zeta-guide.md").write_text(GUIDE.format(title="Zeta guide"), encoding="utf-8")
    (tmp_path / "alpha-guide.md").write_text(GUIDE.format(title="Alpha guide"), encoding="utf-8")
    return tmp_path


def test_cached_best_pages_are_sorted_by_title(best_pages_dir):
    assert [page.slug for page in cached_best_pages()] == ["alpha-guide", "zeta-guide"]


@pytest.mark.django_db
def test_landing_links_every_best_guide_and_the_index(client, best_pages_dir):
    content = client.get(reverse("landing")).content.decode()

    assert 'id="best-guides-heading">Best-of guides</h2>' in content
    assert content.index('href="/best/alpha-guide/"') < content.index('href="/best/zeta-guide/"')
    assert content.count('data-discovery-action="landing_best_guide"') == 2
    assert 'data-discovery-action="landing_best_index"' in content
    assert "Data: November 2026" in content
    assert f'href="{reverse("guides:index")}#how-to">All how-to guides</a>' in content
    assert (
        f'href="{reverse("guides:index")}#best" data-discovery-action="landing_best_index"'
        in content
    )


@pytest.mark.django_db
def test_landing_omits_best_guides_section_without_guides(client, tmp_path, settings):
    settings.BEST_PAGES_DIR = tmp_path / "missing"

    content = client.get(reverse("landing")).content.decode()

    assert "best-guides-heading" not in content
    assert 'data-discovery-action="landing_best_guide"' not in content


@pytest.mark.django_db
def test_primary_navigation_links_guides_and_marks_guide_pages_current(client, best_pages_dir):
    landing = client.get(reverse("landing")).content.decode()
    guide = client.get(reverse("best:page_detail", kwargs={"slug": "alpha-guide"})).content.decode()

    best_index = reverse("guides:index")
    assert landing.count('data-discovery-action="nav_best_guides"') == 2
    assert f'href="{best_index}"' in landing
    nav_link = guide[guide.index(f'<a href="{best_index}"') :]
    nav_link = nav_link[: nav_link.index(">")]
    assert 'aria-current="page"' in nav_link
