import re

import pytest
from django.urls import reverse
from django.utils.html import strip_tags

from apps.repos.models import AwesomeList, AwesomeListItem, Repository

pytestmark = pytest.mark.django_db


@pytest.fixture
def awesome_list():
    awesome_list = AwesomeList.objects.create(
        name="Awesome Video", slug="awesome-video", source_url="https://github.com/a/video"
    )
    for index, language in enumerate(["Python", "Python", "Rust", "Go"]):
        repository = Repository.objects.create(
            full_name=f"owner/clip-{index}",
            owner="owner",
            name=f"clip-{index}",
            url=f"https://github.com/owner/clip-{index}",
            description="Cuts video.",
            language=language,
            stars=100 - index,
            topics=["video-editing"],
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    return awesome_list


def _page(client, url, **params):
    html = client.get(url, params).content.decode()
    title = re.search(r"<title>(.*?)</title>", html, re.S)[1]
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)[1].strip()
    description = re.search(r'<meta name="description" content="([^"]*)"', html)[1]
    return html, title, h1, description


def test_topic_page_names_the_topic_count_and_first_results(client, awesome_list):
    html, title, h1, description = _page(client, reverse("repos:search"), topic="Video-Editing")
    assert title == "GitHub projects tagged video-editing · Browse Awesome"
    assert h1 == "GitHub projects tagged video-editing"
    assert description == (
        "4 GitHub repositories tagged video-editing from curated awesome lists, "
        "including owner/clip-0, owner/clip-1, owner/clip-2."
    )
    assert description in html.split("</header>")[1]
    assert '<meta name="robots" content="noindex, follow"' in html


def test_language_uses_the_stored_spelling_and_combines_with_topic(client, awesome_list):
    url = reverse("repos:search")
    assert _page(client, url, language="python")[2] == "Python GitHub projects"
    _, _, h1, description = _page(client, url, language="rust", topic="video-editing")
    assert h1 == "Rust GitHub projects tagged video-editing"
    assert description.startswith("1 Rust GitHub repository tagged video-editing from")


def test_list_page_keeps_the_list_name(client, awesome_list):
    _, title, h1, description = _page(
        client, awesome_list.get_absolute_url(), topic="video-editing"
    )
    assert h1 == "Awesome Video: projects tagged video-editing"
    assert title == "Awesome Video: projects tagged video-editing · Browse Awesome"
    assert description.startswith("4 GitHub repositories tagged video-editing in Awesome Video")
    assert _page(client, awesome_list.get_absolute_url())[2] == "Awesome Video"


@pytest.mark.parametrize(
    "params",
    [
        {},
        {"topic": "buy-cheap-pills"},
        {"topic": "video-editing", "q": "clip"},
        {"topic": "video-editing", "view": "gems"},
    ],
)
def test_other_pages_keep_the_general_heading(client, awesome_list, params):
    assert _page(client, reverse("repos:search"), **params)[2] == "Search GitHub projects"


def test_filter_suggestions_add_no_page_text(client, awesome_list):
    html = client.get(reverse("repos:search"), {"topic": "video-editing"}).content.decode()
    datalists = re.findall(r"<datalist.*?</datalist>", html, re.S)
    assert len(datalists) >= 8
    assert not "".join(strip_tags(item) for item in datalists).strip()
    assert '<option value="Awesome Video" label="Awesome Video (4)"></option>' in html
    assert '<option value="Python"></option>' in html
