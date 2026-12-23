import re

import pytest
from django.test import override_settings

from apps.repos.editorial import (
    ListIntroValidationError,
    get_list_intro,
    get_list_intros_dir,
    iter_list_intro_validation_errors,
    load_list_intro,
)
from apps.repos.models import AwesomeList

pytestmark = pytest.mark.django_db

INTRO_MARKER = "data-list-intro="


def response_text(response):
    return response.content.decode()


def create_django_list(**overrides):
    fields = {
        "name": "Awesome Django",
        "slug": "awesome-django",
        "source_url": "https://github.com/wsvincent/awesome-django",
        "repo_full_name": "wsvincent/awesome-django",
        "description": "A curated list of awesome things related to Django",
    }
    fields.update(overrides)
    return AwesomeList.objects.create(**fields)


@override_settings(SITE_URL="https://testserver")
def test_list_intro_renders_on_unfiltered_list_page(client):
    awesome_list = create_django_list()

    response = client.get(awesome_list.get_absolute_url())

    assert response.status_code == 200
    content = response_text(response)
    assert f'{INTRO_MARKER}"awesome-django"' in content
    assert "About Awesome Django" in content
    assert "Reviewed by Browse Awesome editors" in content
    assert '<time datetime="2026-12-16">December 16, 2026</time>' in content
    assert 'href="https://github.com/pennersr/django-allauth"' in content
    # Repositories come first; the intro follows them and leaves page metadata alone.
    assert content.index("data-list-repositories") < content.index(INTRO_MARKER)
    assert '<link rel="canonical" href="https://testserver/lists/awesome-django/" />' in content


@pytest.mark.parametrize(
    "params",
    [
        {"q": "auth"},
        {"language": "Python"},
        {"sort": "recent"},
        {"page": "2"},
        {"archived": "yes"},
        {"utm_source": "newsletter"},
    ],
)
def test_list_intro_is_hidden_when_the_page_has_a_query_string(client, params):
    awesome_list = create_django_list()

    response = client.get(awesome_list.get_absolute_url(), params)

    assert response.status_code == 200
    assert INTRO_MARKER not in response_text(response)
    assert "About Awesome Django" not in response_text(response)


def test_list_without_intro_renders_without_intro_section(client):
    awesome_list = AwesomeList.objects.create(
        name="Awesome Go",
        slug="awesome-go",
        source_url="https://github.com/avelino/awesome-go",
        repo_full_name="avelino/awesome-go",
    )

    response = client.get(awesome_list.get_absolute_url())

    assert response.status_code == 200
    assert response.context["list_intro"] is None
    assert INTRO_MARKER not in response_text(response)
    assert "list-intro-heading" not in response_text(response)


def test_list_intro_is_not_shown_when_slug_tracks_a_different_repository(client):
    awesome_list = create_django_list(
        source_url="https://github.com/example/another-list",
        repo_full_name="example/another-list",
    )

    response = client.get(awesome_list.get_absolute_url())

    assert response.status_code == 200
    assert INTRO_MARKER not in response_text(response)


def test_shipped_list_intros_are_valid():
    assert iter_list_intro_validation_errors() == []
    assert len(list(get_list_intros_dir().glob("*.md"))) >= 10


def test_shipped_list_intros_never_link_to_noindexed_repository_pages():
    for path in get_list_intros_dir().glob("*.md"):
        intro = load_list_intro(path)
        hrefs = re.findall(r'href="([^"]+)"', intro.html)
        assert hrefs, path
        for href in hrefs:
            assert not href.startswith("/repos/"), (path, href)
            assert "browseawesome.com/repos/" not in href, (path, href)
            assert href.startswith(("https://github.com/", "/lists/")), (path, href)


def test_list_intro_lookup_is_case_insensitive_on_source():
    assert get_list_intro("awesome-chatgpt-repositories", "taishi-i/awesome-chatgpt-repositories")
    assert get_list_intro("awesome-chatgpt-repositories", "") is None


def write_intro(directory, slug, frontmatter, body="Intro body."):
    path = directory / f"{slug}.md"
    path.write_text(f"---\n{frontmatter}\n---\n\n{body}\n", encoding="utf-8")
    return path


def test_list_intro_requires_editorial_frontmatter(tmp_path):
    path = write_intro(tmp_path, "awesome-go", "slug: awesome-go\nupdated: 2026-12-16")

    with pytest.raises(ListIntroValidationError, match="source, reviewed_by"):
        load_list_intro(path)


def test_list_intro_slug_must_match_filename(tmp_path):
    path = write_intro(
        tmp_path,
        "awesome-go",
        "slug: awesome-rust\nsource: avelino/awesome-go\nupdated: 2026-12-16\n"
        "reviewed_by: Browse Awesome editors",
    )

    with pytest.raises(ListIntroValidationError, match="matches the filename"):
        load_list_intro(path)


def test_list_intro_markdown_is_sanitized(tmp_path):
    write_intro(
        tmp_path,
        "awesome-go",
        "slug: awesome-go\nsource: avelino/awesome-go\nupdated: 2026-12-16\n"
        "reviewed_by: Browse Awesome editors",
        body="Safe [link](https://github.com/avelino/awesome-go).\n\n<script>alert(1)</script>",
    )

    with override_settings(LIST_INTROS_DIR=tmp_path):
        intro = get_list_intro("awesome-go", "avelino/awesome-go")

    assert intro is not None
    assert "<script>" not in intro.html
    assert 'href="https://github.com/avelino/awesome-go"' in intro.html
