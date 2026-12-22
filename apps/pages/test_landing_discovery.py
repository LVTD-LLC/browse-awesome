"""The homepage hands visitors and crawlers to list pages and the similar-repository tool."""

import re

import pytest
from django.core.cache import cache
from django.urls import reverse

from apps.repos.models import AwesomeList, AwesomeListItem, Repository

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def clear_cache():
    cache.clear()
    yield
    cache.clear()


def create_list(slug, source, *, stars=1, repositories=1, **fields):
    awesome_list = AwesomeList.objects.create(
        name=slug.replace("-", " ").title(),
        slug=slug,
        source_url=f"https://github.com/{source}",
        repo_full_name=source,
        stars=stars,
        **fields,
    )
    for number in range(repositories):
        name = f"{slug}-{number}"
        repository = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    return awesome_list


def landing(client):
    return client.get(reverse("landing")).content.decode()


def test_landing_links_reviewed_lists_by_stars_with_their_counts(client):
    create_list("awesome-django", "wsvincent/awesome-django", stars=10, repositories=1)
    create_list("awesome-python", "vinta/awesome-python", stars=300, repositories=2)

    html = landing(client)

    links = re.findall(r'href="([^"]+)" data-discovery-action="landing_list"', html)
    assert links == ["/lists/awesome-python/", "/lists/awesome-django/"]
    assert "2 indexed repositories" in html
    assert "1 indexed repository<" in html
    assert f'href="{reverse("repos:list")}" data-discovery-action="landing_lists_index"' in html


def test_landing_skips_unreviewed_retargeted_empty_and_inactive_lists(client):
    create_list("awesome-go", "avelino/awesome-go")
    create_list("awesome-python", "someone-else/awesome-python")
    create_list("awesome-django", "wsvincent/awesome-django", repositories=0)
    create_list("awesome-agents", "kyrolabs/awesome-agents", is_active=False)

    html = landing(client)

    assert 'data-discovery-action="landing_list"' not in html
    assert "landing-lists-heading" not in html


def test_landing_form_opens_the_similar_repository_tool(client):
    html = landing(client)
    tool = reverse("similar_repositories")

    form = re.search(rf'<form action="{tool}" method="get".*?</form>', html, re.S)[0]
    assert 'name="repo"' in form
    assert '<label class="sr-only" for="similar-repo">' in form
    assert f'href="{tool}#similar-how-to-read" data-discovery-action="landing_similar_tool"' in html
    assert "<title>Browse Awesome: Search Projects From GitHub Awesome Lists</title>" in html
