import re
from html import unescape

import pytest
from django.core.cache import cache
from django.urls import reverse

from apps.repos.models import AwesomeList, AwesomeListItem, Repository
from apps.repos.search_services import awesome_list_search_queryset
from apps.repos.search_terms import github_query, search_terms
from apps.repos.services import repository_search_queryset

pytestmark = pytest.mark.django_db


@pytest.fixture(autouse=True)
def fresh_vocabulary():
    cache.clear()
    yield
    cache.clear()


@pytest.fixture
def catalog():
    awesome_list = AwesomeList.objects.create(
        name="Awesome Selfhosted",
        slug="awesome-selfhosted",
        source_url="https://github.com/awesome-selfhosted/awesome-selfhosted",
        repo_full_name="awesome-selfhosted/awesome-selfhosted",
        description="Software you can host yourself.",
    )
    rows = [
        (
            "immich-app/immich",
            "Photo and video management",
            "TypeScript",
            ["self-hosted", "photos"],
        ),
        ("mongo/mongodb", "A web database framework", "C++", ["database"]),
        ("gin-gonic/gin", "HTTP web framework", "Go", ["framework"]),
        ("a/squeeze", "Shrinks files", "Rust", ["compression"]),
        ("b/squash", "Shrinks images", "Rust", ["compression", "image"]),
        ("c/pack", "Shrinks logs", "C", ["compression"]),
    ]
    for index, (full_name, description, language, topics) in enumerate(rows):
        owner, name = full_name.split("/")
        repository = Repository.objects.create(
            full_name=full_name,
            owner=owner,
            name=name,
            url=f"https://github.com/{full_name}",
            description=description,
            language=language,
            topics=topics,
            stars=100 - index,
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    return awesome_list


def _names(q, **params):
    return [repository.full_name for repository in repository_search_queryset({"q": q, **params})]


@pytest.mark.parametrize(
    ("q", "expected"),
    [
        ("https://github.com/immich-app/immich", ("immich-app", "immich")),
        ("github.com/immich-app/immich.git", ("immich-app", "immich")),
        ("http://www.GitHub.com/a/b/tree/main?tab=readme#top", ("a", "b")),
        ("https://github.com/immich-app/", ("immich-app", "")),
        ("immich-app/immich", None),
        ("https://gitlab.com/a/b", None),
        ("https://github.com/a/b photos", None),
        ("https://github.com/topics/python", None),
        ("https://github.com/orgs/python", None),
        ("", None),
    ],
)
def test_github_query(q, expected):
    assert github_query(q) == expected


def test_search_terms_keep_quoted_text_together():
    assert search_terms('photo "self hosted"  photo') == ["photo", "self hosted"]
    assert search_terms('"') == ['"']


def test_words_match_in_any_order_and_field(catalog):
    assert _names("self hosted photo") == ["immich-app/immich"]
    assert _names("photo typescript hosted") == ["immich-app/immich"]
    assert _names("photo rust") == []
    assert _names('"video management"') == ["immich-app/immich"]
    assert _names('"management video"') == []


def test_short_words_match_whole_words_next_to_other_words(catalog):
    assert _names("go web framework") == ["gin-gonic/gin"]
    assert "mongo/mongodb" in _names("go")


def test_short_words_keep_plurals_and_text_exactly_as_typed(catalog):
    repository = Repository.objects.get(full_name="gin-gonic/gin")
    for description, q in [
        ("Build REST APIs", "rest api"),
        ("Build REST APIs", "api build"),
        ("Static site gen_x", "static site gen"),
        ("图像处理工具 数据库", "处理工具 数据库"),
        ("Un été sur le web", "web été"),
    ]:
        repository.description = description
        repository.save(update_fields=["description"])
        assert _names(q) == ["gin-gonic/gin"], q


def test_github_addresses_find_the_repository_in_either_mode(catalog):
    address = "https://github.com/Immich-App/immich?tab=readme-ov-file"
    assert _names(address) == ["immich-app/immich"]
    assert _names(address, mode="semantic") == ["immich-app/immich"]
    assert _names("https://github.com/immich-app") == ["immich-app/immich"]


def test_list_directory_search_uses_the_same_rules(catalog):
    for q in ("yourself awesome", "https://github.com/awesome-selfhosted/awesome-selfhosted"):
        assert list(awesome_list_search_queryset({"q": q})) == [catalog]
    assert not awesome_list_search_queryset({"q": "https://github.com/a/squeeze"}).exists()


def _empty_section(response):
    html = response.content.decode()
    assert 'id="empty-results-heading"' in html
    return unescape(re.sub(r"\s+", " ", html.split('aria-labelledby="empty-results-heading"')[1]))


def test_misspelled_word_offers_a_search_that_finds_something(client, catalog):
    for url in (reverse("repos:search"), catalog.get_absolute_url()):
        section = _empty_section(client.get(url, {"q": "comression", "language": "Rust"}))
        assert "Search for “compression”" in section
        assert f'href="{url}?q=compression&language=Rust"' in section
    # The corrected search would be empty too, so it is not offered. No sample repository
    # has a recent push, so the hidden gems view is empty.
    for url in (reverse("repos:search"), catalog.get_absolute_url()):
        for params in ({"language": "Go"}, {"view": "gems"}):
            response = client.get(url, {"q": "comression", **params})
            assert "Search for “" not in _empty_section(response)


def test_missing_repository_is_named_and_linked(client, catalog):
    response = client.get(reverse("repos:search"), {"q": "https://github.com/x/y-z"})
    section = _empty_section(response)
    assert "x/y-z is not in this catalog" in section
    assert 'href="https://github.com/x/y-z"' in section
    assert f'href="{reverse("repo_check")}#repo=x/y-z"' in section
    assert "Search by meaning" not in section


def test_filtered_out_repository_is_not_called_missing(client, catalog):
    response = client.get(
        reverse("repos:search"),
        {"q": "https://github.com/immich-app/immich", "language": "Go"},
    )
    section = _empty_section(response)
    assert "is not in this catalog" not in section
    assert "Remove filters, keep search" in section


def test_repository_hidden_from_search_is_not_called_missing(client, catalog):
    Repository.objects.filter(full_name="a/squeeze").update(is_awesome_list_candidate=True)
    response = client.get(reverse("repos:search"), {"q": "https://github.com/a/squeeze"})
    assert "is not in this catalog" not in _empty_section(response)


def test_pasted_awesome_list_links_to_its_page(client, catalog):
    response = client.get(
        reverse("repos:search"),
        {"q": "https://github.com/awesome-selfhosted/awesome-selfhosted"},
    )
    section = _empty_section(response)
    assert "is an awesome list" in section
    assert f'href="{catalog.get_absolute_url()}"' in section


def test_search_by_meaning_is_a_button_with_only_the_query(client, catalog):
    response = client.get(reverse("repos:search"), {"q": 'zzz "<b>"', "language": "Go"})
    section = _empty_section(response)
    form = section.split("<form")[1].split("</form>")[0]
    assert 'name="mode" value="semantic"' in form
    assert "language" not in form
    assert "<b>" not in response.content.decode().split("empty-results-heading")[1]
