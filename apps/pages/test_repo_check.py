"""Contracts for the browser-side repository check page and its inbound links."""

import json
import re

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.repos.models import Repository
from awesome_repos.sitemaps import StaticViewSitemap


@pytest.fixture
def page(client, db, settings):
    settings.SITE_URL = "https://browseawesome.com"
    response = client.get(reverse("repo_check"))
    assert response.status_code == 200
    return response.content.decode()


def test_page_is_indexable_and_describes_the_tool(page):
    url = "https://browseawesome.com/tools/github-repo-safety-check/"
    assert f'<link rel="canonical" href="{url}"' in page
    assert '<meta name="robots" content="index, follow"' in page
    assert page.count("<h1") == 1
    graphs = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', page, re.DOTALL
        )
    ]
    app = next(
        node
        for graph in graphs
        for node in graph.get("@graph", [])
        if node["@type"] == "WebApplication"
    )
    assert app["url"] == url
    assert "not a malware scanner" in app["description"]


def test_linked_repository_leaves_the_address_before_analytics_loads(page):
    strip = page.index("window.repoCheckFragment")
    assert strip < page.index("js/modules/repo-check.js")
    for tracker in ("plausible", "js/modules/analytics.js"):
        if tracker in page:
            assert strip < page.index(tracker)


def test_results_and_form_are_excluded_from_autocapture(page):
    for marker in ("data-repo-check-output", "data-repo-check-status", "<form"):
        tag = next(tag for tag in re.findall(r"<[a-z]+[^>]*>", page) if marker in tag)
        if marker == "<form":
            tag = next(tag for tag in re.findall(r"<form[^>]*>", page) if "ph-no-capture" in tag)
        assert "ph-no-capture" in tag


def test_page_never_reads_a_submitted_repository(client, db):
    response = client.get(reverse("repo_check"), {"repo": "secret-owner/secret-repo"})
    assert "secret-owner" not in response.content.decode()
    assert client.post(reverse("repo_check")).status_code == 405


@pytest.mark.django_db
def test_page_is_linked_from_tools_guide_and_catalog(client):
    Repository.objects.create(
        full_name="owner/project",
        owner="owner",
        name="project",
        url="https://github.com/owner/project",
        last_synced_at=timezone.now(),
    )
    path = reverse("repo_check")
    guide = reverse("blog:post_detail", kwargs={"slug": "how-to-check-if-a-github-repo-is-safe"})
    for inbound in (reverse("tools"), reverse("landing"), reverse("hidden_gems"), guide):
        assert f'href="{path}"' in client.get(inbound).content.decode(), inbound
    detail = client.get(reverse("repos:repo_detail", kwargs={"owner": "owner", "name": "project"}))
    assert f'href="{path}#repo=owner/project"' in detail.content.decode()


def test_page_is_in_the_static_sitemap():
    sitemap = StaticViewSitemap()
    assert "repo_check" in sitemap.items()
    assert sitemap.location("repo_check") == reverse("repo_check")
    assert sitemap.lastmod("repo_check").date().isoformat() == "2026-12-25"
