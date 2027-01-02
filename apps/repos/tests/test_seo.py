import re
from datetime import date, timedelta

import pytest
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone

from apps.repos.models import (
    AwesomeList,
    AwesomeListItem,
    NewsletterCadence,
    Repository,
    RepositoryNewsletterIssue,
)
from awesome_repos.sitemaps import RepositoryNewsletterIssueSitemap

pytestmark = pytest.mark.django_db


def response_text(response):
    return response.content.decode()


@override_settings(SITE_URL="https://testserver")
def test_public_search_page_has_complete_seo_metadata(client):
    response = client.get(reverse("repos:search"))

    assert response.status_code == 200
    content = response_text(response)
    assert "<title>Search GitHub Projects by Language, License and Activity</title>" in content
    assert (
        '<meta name="description" content="Search 0 GitHub projects picked by the curators of 0 '
        "awesome lists. Filter by language, license, stars and last update, or sort by star "
        'growth." />' in content
    )
    assert '<meta name="robots" content="index, follow" />' in content
    assert '<link rel="canonical" href="https://testserver/repos/" />' in content
    assert (
        '<meta property="og:title" content="Search GitHub Projects by Language, License '
        'and Activity" />' in content
    )
    assert '<meta name="twitter:card" content="summary_large_image" />' in content
    assert '<meta name="keywords"' not in content


@override_settings(SITE_URL="https://testserver")
def test_repository_detail_has_page_specific_metadata_and_schema(client):
    repository = Repository.objects.create(
        full_name="django/django",
        owner="django",
        name="django",
        url="https://github.com/django/django",
        description="The Web framework for perfectionists with deadlines.",
        language="Python",
    )

    response = client.get(repository.get_absolute_url())

    assert response.status_code == 200
    content = response_text(response)
    assert "<title>django/django · Browse Awesome</title>" in content
    assert (
        '<meta name="description" content="The Web framework for perfectionists with deadlines." />'
        in content
    )
    assert '<link rel="canonical" href="https://testserver/repos/django/django/" />' in content
    assert '<meta name="robots" content="noindex, follow" />' in content
    assert response.headers["X-Robots-Tag"] == "noindex, follow"
    assert '<meta property="og:type" content="article" />' in content
    assert (
        '<meta property="og:image" '
        'content="https://testserver/repos/django/django/og.png" />' in content
    )
    assert (
        '<meta property="og:image:alt"\n'
        '      content="django/django repository activity on Browse Awesome" />' in content
    )
    assert (
        '<meta name="twitter:image" '
        'content="https://testserver/repos/django/django/og.png" />' in content
    )
    assert '"@type": "SoftwareSourceCode"' in content
    assert '"codeRepository": "https://github.com/django/django"' in content
    assert '"url": "https://testserver/repos/django/django/"' in content


@pytest.mark.parametrize(
    ("archived", "synced", "status_label", "metadata_label"),
    [
        (False, True, "Not archived", "No"),
        (True, True, "Archived", "Yes"),
        (False, False, "Archive status not checked", "Not checked"),
        (True, False, "Archive status not checked", "Not checked"),
    ],
)
def test_repository_archive_status_does_not_assert_maintenance(
    client, archived, synced, status_label, metadata_label
):
    # Even stale, high-star records must not imply current maintenance.
    repository = Repository.objects.create(
        full_name="example/project",
        owner="example",
        name="project",
        url="https://github.com/example/project",
        stars=100_000,
        is_archived=archived,
        last_synced_at=timezone.now() - timedelta(days=180) if synced else None,
        github_pushed_at=timezone.now() - timedelta(days=365),
    )

    response = client.get(repository.get_absolute_url())
    content = response_text(response)

    assert response.status_code == 200
    assert f">{status_label}</span>" in content
    assert f">{metadata_label}</dd>" in content
    assert "Actively maintained" not in content
    assert "not a maintenance assessment" in content
    checklist_path = reverse(
        "blog:post_detail", kwargs={"slug": "how-to-shortlist-github-repositories"}
    )
    assert f'href="{checklist_path}"' in content
    assert client.get(checklist_path).status_code == 200


@override_settings(SITE_URL="https://testserver")
def test_awesome_list_detail_has_page_specific_metadata_and_schema(client):
    awesome_list = AwesomeList.objects.create(
        name="Awesome Django",
        slug="awesome-django",
        source_url="https://github.com/wsvincent/awesome-django",
        description="Curated Django packages and resources.",
    )

    response = client.get(awesome_list.get_absolute_url())

    assert response.status_code == 200
    content = response_text(response)
    assert "<title>Awesome Django · Browse Awesome</title>" in content
    assert '<meta name="description" content="Curated Django packages and resources." />' in content
    assert '<link rel="canonical" href="https://testserver/lists/awesome-django/" />' in content
    assert '"@type": "CollectionPage"' in content
    assert '"url": "https://testserver/lists/awesome-django/"' in content


@override_settings(SITE_URL="https://testserver")
def test_filtered_and_paginated_catalog_pages_are_noindex(client):
    awesome_list = AwesomeList.objects.create(
        name="Awesome Python",
        slug="awesome-python",
        source_url="https://github.com/vinta/awesome-python",
    )
    list_url = awesome_list.get_absolute_url()

    unfiltered = [reverse("repos:search"), reverse("repos:list"), list_url]
    for url in unfiltered:
        content = response_text(client.get(url))
        assert '<meta name="robots" content="index, follow" />' in content, url

    filtered = [
        f"{reverse('repos:search')}?topic=ai",
        f"{reverse('repos:search')}?page=2",
        f"{reverse('repos:list')}?q=python",
        f"{list_url}?topic=qt",
        f"{list_url}?page=2&topic=ai",
    ]
    for url in filtered:
        response = client.get(url)
        assert response.status_code in {200, 404}, url
        if response.status_code == 200:
            content = response_text(response)
            assert '<meta name="robots" content="noindex, follow" />' in content, url
    assert '<link rel="canonical" href="https://testserver/lists/awesome-python/" />' in (
        response_text(client.get(f"{list_url}?topic=qt"))
    )


def test_selfhosted_bookmark_discovery_uses_current_list_route_and_scoped_search(client):
    awesome_list = AwesomeList.objects.create(
        name="Awesome Selfhosted",
        slug="selfhosted-current-slug",
        source_url="https://github.com/awesome-selfhosted/awesome-selfhosted",
        repo_full_name="awesome-selfhosted/awesome-selfhosted",
    )
    for name, description, in_list in (
        ("bookmarks", "A bookmark manager", True),
        ("calendar", "A calendar server", True),
        ("other-bookmarks", "A bookmark manager outside this list", False),
    ):
        repository = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
            description=description,
        )
        if in_list:
            AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)

    list_path = awesome_list.get_absolute_url()
    response = client.get(list_path)

    assert response.status_code == 200
    content = response_text(response)
    assert "Looking for a bookmark manager?" in content
    assert 'data-discovery-action="selfhosted_bookmarks"' in content
    assert 'data-discovery-action="selfhosted_checklist"' in content
    assert f'href="{list_path}?q=bookmark"' in content
    assert 'href="/blog/how-to-shortlist-github-repositories/"' in content
    assert 'href="/blog/test-saved-webpages-offline/"' in content
    assert 'data-discovery-action="selfhosted_offline_test"' in content

    search_response = client.get(list_path, {"q": "bookmark"})

    assert search_response.status_code == 200
    assert [repo.full_name for repo in search_response.context["page_obj"]] == ["example/bookmarks"]
    assert "Looking for a bookmark manager?" not in response_text(search_response)
    assert 'href="/blog/test-saved-webpages-offline/"' not in response_text(search_response)


@pytest.mark.parametrize(
    ("source", "slug", "heading"),
    [
        (
            "awesome-selfhosted/awesome-selfhosted",
            "awesome-selfhosted",
            "Looking for a bookmark manager?",
        ),
        (
            "bradAGI/awesome-cli-coding-agents",
            "awesome-cli-coding-agents",
            "Find the right part of your coding-agent workflow",
        ),
        (
            "taishi-i/awesome-ChatGPT-repositories",
            "awesome-chatgpt-repositories",
            "Find a ChatGPT-related project for your task",
        ),
        (
            "wsvincent/awesome-django",
            "awesome-django",
            "Adding a package or studying a Django app?",
        ),
    ],
)
@pytest.mark.parametrize(
    "params",
    [
        {"language": "Python"},
        {"topic": "bookmarks"},
        {"mode": "semantic"},
        {"sort": "recent"},
        {"page": "2"},
        {"page": "last"},
    ],
)
def test_task_discovery_does_not_interrupt_refined_browsing(client, params, source, slug, heading):
    awesome_list = AwesomeList.objects.create(
        name="Task-specific list",
        slug=slug,
        source_url=f"https://github.com/{source}",
        repo_full_name=source,
    )

    response = client.get(awesome_list.get_absolute_url(), params)

    assert response.status_code == 200
    assert heading not in response_text(response)
    assert 'href="/blog/test-saved-webpages-offline/"' not in response_text(response)


@pytest.mark.parametrize(
    "slug",
    [
        "awesome-selfhosted",
        "awesome-cli-coding-agents",
        "awesome-chatgpt-repositories",
        "awesome-python",
        "awesome-django",
    ],
)
def test_task_discovery_matches_list_source_not_reused_slug(client, slug):
    awesome_list = AwesomeList.objects.create(
        name="Another list",
        slug=slug,
        source_url="https://github.com/example/another-list",
        repo_full_name="example/another-list",
    )
    if slug == "awesome-python":
        for identity in ("pallets/click", "fastapi/typer"):
            owner, name = identity.split("/")
            repository = Repository.objects.create(
                full_name=identity, owner=owner, name=name, url=f"https://github.com/{identity}"
            )
            AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)

    response = client.get(awesome_list.get_absolute_url())

    assert response.status_code == 200
    assert "Looking for a bookmark manager?" not in response_text(response)
    assert "Find the right part of your coding-agent workflow" not in response_text(response)
    assert "Find a ChatGPT-related project for your task" not in response_text(response)
    assert "Building a Python command-line app?" not in response_text(response)
    assert "Adding a package or studying a Django app?" not in response_text(response)
    assert 'href="/blog/test-saved-webpages-offline/"' not in response_text(response)


def test_coding_agent_discovery_searches_current_list_not_global_catalog(client):
    awesome_list = AwesomeList.objects.create(
        name="Coding tools",
        slug="coding-current-slug",
        source_url="https://github.com/bradAGI/awesome-cli-coding-agents",
        repo_full_name="bradAGI/awesome-cli-coding-agents",
    )
    for name, description, in_list in (
        ("agent", "A coding agent for repo tasks", True),
        ("terminal", "A multiplexer for several sessions", True),
        ("harness", "An agent harness", True),
        ("outside", "A coding agent and multiplexer harness outside this list", False),
    ):
        repository = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
            description=description,
        )
        if in_list:
            AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)

    path = awesome_list.get_absolute_url()
    response = client.get(path)
    content = response_text(response)
    assert response.status_code == 200
    assert "text matches, not verified categories or recommendations" in content
    assert 'href="/blog/search-awesome-lists-with-mcp/"' in content
    assert 'href="/blog/how-to-shortlist-github-repositories/"' in content
    for query, encoded, action, expected in (
        ("coding agent", "coding+agent", "coding_agents", "example/agent"),
        ("multiplexer", "multiplexer", "coding_multiplexers", "example/terminal"),
        ("harness", "harness", "coding_harnesses", "example/harness"),
    ):
        assert f'href="{path}?q={encoded}"' in content
        assert f'data-discovery-action="{action}"' in content
        filtered = client.get(path, {"q": query})
        assert filtered.status_code == 200
        assert [repo.full_name for repo in filtered.context["page_obj"]] == [expected]
        assert "Find the right part of your coding-agent workflow" not in response_text(filtered)


def test_chatgpt_discovery_uses_current_source_route_and_scoped_text_search(client):
    awesome_list = AwesomeList.objects.create(
        name="AI tools",
        slug="chatgpt-current-slug",
        source_url="https://github.com/taishi-i/awesome-ChatGPT-repositories",
        repo_full_name="taishi-i/awesome-ChatGPT-repositories",
    )
    for name, description, in_list in (
        ("browser-tool", "A browser extension", True),
        ("telegram-tool", "A Telegram integration", True),
        ("ollama-tool", "An Ollama interface", True),
        ("outside", "A browser and Telegram tool for Ollama", False),
    ):
        repository = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
            description=description,
        )
        if in_list:
            AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)

    path = awesome_list.get_absolute_url()
    response = client.get(path)
    content = response_text(response)
    assert response.status_code == 200
    assert "Matches are not verified categories" in content
    assert "local-only operation, or free model access" in content
    assert 'data-discovery-action="chatgpt_checklist"' in content
    for query in ("browser", "telegram", "ollama"):
        assert f'href="{path}?q={query}"' in content
        assert f'data-discovery-action="chatgpt_{query}"' in content
        filtered = client.get(path, {"q": query})
        assert filtered.status_code == 200
        assert [repo.full_name for repo in filtered.context["page_obj"]] == [
            f"example/{query}-tool"
        ]
        assert "Find a ChatGPT-related project for your task" not in response_text(filtered)


def test_django_task_choice_uses_current_list_route_and_upstream_sections(client):
    awesome_list = AwesomeList.objects.create(
        name="Django resources",
        slug="current-django-route",
        source_url="https://github.com/wsvincent/awesome-django",
        repo_full_name="wsvincent/awesome-django",
    )
    for name, in_list in (("accounts", True), ("outside", False)):
        repository = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
            description="Authentication for a Django application",
        )
        if in_list:
            AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)

    path = awesome_list.get_absolute_url()
    response = client.get(path)
    content = response_text(response)
    assert response.status_code == 200
    assert f'href="{path}?q=authentication"' in content
    assert 'href="https://github.com/wsvincent/awesome-django#open-source-projects"' in content
    assert 'href="https://github.com/wsvincent/awesome-django#third-party-packages"' in content
    assert 'href="/blog/find-django-github-projects/"' in content
    assert "text matches, not a verified package category" in content
    filtered = client.get(path, {"q": "authentication"})
    assert [repo.full_name for repo in filtered.context["page_obj"]] == ["example/accounts"]
    assert "Adding a package or studying a Django app?" not in response_text(filtered)
    for field in ("is_archived", "is_disabled"):
        setattr(awesome_list, field, True)
        awesome_list.save(update_fields=[field])
        assert "Adding a package or studying a Django app?" not in response_text(client.get(path))
        setattr(awesome_list, field, False)
        awesome_list.save(update_fields=[field])


def test_python_cli_pair_is_same_list_available_and_does_not_interrupt_search(client):
    awesome_list = AwesomeList.objects.create(
        name="Python libraries",
        slug="current-python-route",
        source_url="https://github.com/vinta/awesome-python",
        repo_full_name="vinta/awesome-python",
    )
    repositories = []
    for identity in ("pallets/click", "fastapi/typer"):
        owner, name = identity.split("/")
        repository = Repository.objects.create(
            full_name=identity, owner=owner, name=name, url=f"https://github.com/{identity}"
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
        repositories.append(repository)

    path = awesome_list.get_absolute_url()
    response = client.get(path)
    assert response.status_code == 200
    content = response_text(response)
    assert "Building a Python command-line app?" in content
    assert "not a ranking or a compatibility test" in content
    assert 'href="/blog/python-cli-library-comparison/"' in content
    assert 'href="/blog/python-pdf-library-comparison/"' in content
    comparison_url = (
        reverse("compare_repositories") + "?first=pallets%2Fclick&second=fastapi%2Ftyper"
    )
    assert f'href="{comparison_url.replace("&", "&amp;")}"' in content
    compared = client.get(comparison_url)
    assert compared.status_code == 200
    assert compared.context["comparison_state"] == "compared"
    for repository in repositories:
        assert f'href="{repository.get_absolute_url()}"' in content
    for params in ({"q": "click"}, {"sort": "recent"}, {"mode": "semantic"}, {"page": "2"}):
        assert "Building a Python command-line app?" not in response_text(client.get(path, params))

    fire = Repository.objects.create(
        full_name="google/python-fire",
        owner="google",
        name="python-fire",
        url="https://github.com/google/python-fire",
    )
    assert fire.get_absolute_url() not in content
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=fire)
    assert f'href="{fire.get_absolute_url()}"' in response_text(client.get(path))

    typer = repositories[1]
    for field in ("is_disabled", "is_archived", "is_awesome_list_candidate"):
        setattr(typer, field, True)
        typer.save(update_fields=[field])
        assert "Building a Python command-line app?" not in response_text(client.get(path))
        setattr(typer, field, False)
        typer.save(update_fields=[field])
    AwesomeListItem.objects.filter(awesome_list=awesome_list, repository=typer).delete()
    assert "Building a Python command-line app?" not in response_text(client.get(path))


@override_settings(SITE_URL="https://testserver")
def test_repository_update_list_has_repository_specific_seo_description(client):
    repository = Repository.objects.create(
        full_name="django/django",
        owner="django",
        name="django",
        url="https://github.com/django/django",
        description="The Web framework for perfectionists with deadlines.",
    )

    response = client.get(
        reverse(
            "repos:newsletter_issue_list",
            kwargs={"owner": repository.owner, "name": repository.name},
        )
    )

    assert response.status_code == 200
    content = response_text(response)
    assert "<title>django/django updates · Browse Awesome</title>" in content
    assert (
        '<meta name="description" content="django/django development updates with generated '
        'weekly and monthly commit summaries, RSS feeds, and email subscriptions." />' in content
    )
    assert (
        '<link rel="canonical" href="https://testserver/repos/django/django/updates/" />' in content
    )
    assert '"@type": "CollectionPage"' in content
    assert "weekly updates" in content
    # No published update yet: the page is an empty subscription stub.
    assert '<meta name="robots" content="noindex, follow" />' in content
    assert response["X-Robots-Tag"] == "noindex, follow"


def test_repository_update_list_is_indexable_only_with_published_updates(client):
    repository = Repository.objects.create(
        full_name="django/django",
        owner="django",
        name="django",
        url="https://github.com/django/django",
    )
    path = reverse(
        "repos:newsletter_issue_list",
        kwargs={"owner": repository.owner, "name": repository.name},
    )
    issue = RepositoryNewsletterIssue.objects.create(
        repository=repository,
        cadence=NewsletterCadence.WEEKLY,
        period_start=date(2026, 5, 25),
        period_end=date(2026, 5, 31),
        slug="2026-05-25",
        title="Django weekly update",
        content_markdown="## Changes",
        content_html="<h2>Changes</h2>",
        commit_count=3,
    )

    draft_response = client.get(path)
    assert '<meta name="robots" content="noindex, follow" />' in response_text(draft_response)
    assert draft_response["X-Robots-Tag"] == "noindex, follow"

    issue.published_at = timezone.now()
    issue.save(update_fields=["published_at"])

    published_response = client.get(path)
    assert published_response.status_code == 200
    assert '<meta name="robots" content="index, follow" />' in response_text(published_response)
    assert "X-Robots-Tag" not in published_response


@override_settings(SITE_URL="https://testserver")
def test_repository_update_detail_has_unique_seo_description(client):
    repository = Repository.objects.create(
        full_name="django/django",
        owner="django",
        name="django",
        url="https://github.com/django/django",
        description="The Web framework for perfectionists with deadlines.",
    )
    issue = RepositoryNewsletterIssue.objects.create(
        repository=repository,
        cadence=NewsletterCadence.WEEKLY,
        period_start=date(2026, 5, 25),
        period_end=date(2026, 5, 31),
        slug="2026-05-25",
        title="Django weekly update",
        content_markdown="## Changes\n- Added tracking.",
        content_html="<h2>Changes</h2><ul><li>Added tracking.</li></ul>",
        commit_count=3,
        published_at=timezone.now(),
    )

    response = client.get(issue.get_absolute_url())

    assert response.status_code == 200
    content = response_text(response)
    assert "<title>Django weekly update · Browse Awesome</title>" in content
    assert (
        '<meta name="description" content="Read the django/django weekly development update '
        'for 2026-05-25 to 2026-05-31, summarizing 3 commits." />' in content
    )
    assert (
        '<link rel="canonical" '
        'href="https://testserver/repos/django/django/updates/weekly/2026-05-25/" />' in content
    )
    assert '"@type": "Article"' in content
    assert '"about": {' in content


@override_settings(SITE_URL="https://awesome.example")
def test_robots_txt_blocks_repository_details_and_advertises_sitemap(client):
    response = client.get("/robots.txt")

    assert response.status_code == 200
    assert response["Content-Type"].startswith("text/plain")
    assert response_text(response) == (
        "User-agent: *\n"
        "Allow: /\n"
        "Allow: /repos/$\n"
        "Allow: /repos/*/*/updates/\n"
        "Disallow: /repos/*/\n"
        "Disallow: /repos/*/*/updates/*/feed.xml\n"
        "Disallow: /repos/?\n"
        "Disallow: /lists/*/?\n"
        "Disallow: /tools/compare-github-repositories/?\n"
        "Disallow: /tools/similar-github-repositories/?\n"
        "Disallow: /accounts/\n"
        "Sitemap: https://awesome.example/sitemap.xml\n"
    )


def _robots_allows(rules, path):
    """Longest-match robots.txt evaluation (RFC 9309, as Google and Bing apply it)."""
    best_length, allowed = -1, True
    for directive, pattern in rules:
        regex = re.escape(pattern).replace(r"\*", ".*")
        if regex.endswith(r"\$"):
            regex = regex[:-2] + "$"
        if re.match(regex, path) and len(pattern) >= best_length:
            if len(pattern) > best_length or directive == "allow":
                allowed = directive == "allow"
            best_length = len(pattern)
    return allowed


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("/", True),
        ("/guides/", True),
        ("/best/modern-cli-tools/", True),
        ("/lists/", True),
        ("/lists/?page=2", True),
        ("/lists/awesome-python/", True),
        ("/repos/", True),
        ("/repos/django/django/updates/", True),
        ("/repos/django/django/updates/weekly/2026-05-25/", True),
        ("/repos/django/django/updates/weekly/feed.xml", False),
        ("/tools/compare-github-repositories/", True),
        ("/tools/similar-github-repositories/", True),
        ("/repos/django/django/", False),
        ("/repos/?topic=koa", False),
        ("/repos/?list=awesome-zig&sort=stars_growth_7d&page=2", False),
        ("/lists/awesome-python/?topic=cli", False),
        ("/lists/awesome-python/?page=2", False),
        ("/tools/compare-github-repositories/?first=psf/requests", False),
        ("/tools/similar-github-repositories/?repo=psf/requests", False),
        ("/accounts/login/", False),
    ],
)
def test_robots_txt_keeps_crawlers_off_filtered_catalog_urls(client, path, expected):
    lines = response_text(client.get("/robots.txt")).splitlines()
    rules = [
        (line.split(":", 1)[0].lower(), line.split(":", 1)[1].strip())
        for line in lines
        if line.startswith(("Allow:", "Disallow:"))
    ]

    assert _robots_allows(rules, path) is expected


@override_settings(
    SITE_URL="https://awesome.example",
    ALLOWED_HOSTS=["awesome.example", "testserver"],
)
def test_sitemap_is_flat_and_only_lists_landing_pages(client):
    repository = Repository.objects.create(
        full_name="django/django",
        owner="django",
        name="django",
        url="https://github.com/django/django",
        description="The Web framework for perfectionists with deadlines.",
    )
    Repository.objects.create(
        full_name="django/channels",
        owner="django",
        name="channels",
        url="https://github.com/django/channels",
        description="Archived Django Channels repository.",
        is_archived=True,
    )
    archived_repository = Repository.objects.get(full_name="django/channels")
    disabled_repository = Repository.objects.create(
        full_name="django/disabled",
        owner="django",
        name="disabled",
        url="https://github.com/django/disabled",
        description="Disabled Django repository.",
        is_disabled=True,
    )
    AwesomeList.objects.create(
        name="Awesome Django",
        slug="awesome-django",
        source_url="https://github.com/wsvincent/awesome-django",
        description="Curated Django packages and resources.",
    )
    issue = RepositoryNewsletterIssue.objects.create(
        repository=repository,
        cadence=NewsletterCadence.WEEKLY,
        period_start=date(2026, 5, 25),
        period_end=date(2026, 5, 31),
        slug="2026-05-25",
        title="Django weekly update",
        content_markdown="## Changes\n- Added tracking.",
        content_html="<h2>Changes</h2><ul><li>Added tracking.</li></ul>",
        commit_count=3,
        published_at=timezone.now() - timedelta(days=1),
    )
    archived_issue = RepositoryNewsletterIssue.objects.create(
        repository=archived_repository,
        cadence=NewsletterCadence.WEEKLY,
        period_start=date(2026, 5, 25),
        period_end=date(2026, 5, 31),
        slug="2026-05-25",
        title="Archived weekly update",
        content_markdown="## Changes\n- Hidden.",
        content_html="<h2>Changes</h2><ul><li>Hidden.</li></ul>",
        commit_count=1,
        published_at=timezone.now(),
    )
    RepositoryNewsletterIssue.objects.create(
        repository=disabled_repository,
        cadence=NewsletterCadence.WEEKLY,
        period_start=date(2026, 5, 25),
        period_end=date(2026, 5, 31),
        slug="2026-05-25",
        title="Disabled weekly update",
        content_markdown="## Changes\n- Hidden.",
        content_html="<h2>Changes</h2><ul><li>Hidden.</li></ul>",
        commit_count=1,
        published_at=timezone.now(),
    )

    response = client.get("/sitemap.xml", headers={"host": "awesome.example"})

    assert response.status_code == 200
    content = response_text(response)
    # One flat URL set with only static pages, guides, blog posts and /best/ pages.
    assert "<urlset" in content
    assert "<sitemapindex" not in content
    assert "<loc>https://awesome.example/</loc>" in content
    assert "<loc>https://awesome.example/lists/</loc>" in content
    assert "<loc>https://awesome.example/updates/</loc>" not in content
    assert "<loc>https://awesome.example/guides/</loc>" in content
    assert "/blog/" in content
    assert "/best/" in content
    assert "<loc>https://awesome.example/repos/django/django/</loc>" not in content
    assert "<loc>https://awesome.example/lists/awesome-django/</loc>" not in content
    assert "<loc>https://awesome.example/repos/django/django/updates/</loc>" not in content
    assert f"<loc>https://awesome.example{issue.get_absolute_url()}</loc>" not in content
    assert f"{archived_issue.get_absolute_url()}</loc>" not in content

    for legacy in (
        "/sitemap-static.xml",
        "/sitemap-awesome_lists.xml",
        "/sitemap-repository_updates.xml",
        "/sitemap-repository_update_issues.xml",
        "/sitemap-blog_posts.xml?p=2",
    ):
        legacy_response = client.get(legacy)
        assert legacy_response.status_code == 301, legacy
        assert legacy_response["Location"] == "/sitemap.xml", legacy

    assert RepositoryNewsletterIssueSitemap().lastmod(issue) == issue.updated_at
