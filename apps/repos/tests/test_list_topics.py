import re
from html import unescape

import pytest
from django.urls import reverse

from apps.repos import services
from apps.repos.list_topics import best_topic, lists_with_topic, topic_candidates
from apps.repos.models import AwesomeList, AwesomeListItem, Repository
from apps.repos.search_services import awesome_list_search_queryset, search_awesome_lists_payload
from apps.repos.search_terms import list_query


def _list(name, *, stars=0, **fields):
    slug = name.lower().replace(" ", "-")
    return AwesomeList.objects.create(
        name=name,
        slug=slug,
        repo_full_name=f"curator/{slug}",
        source_url=f"https://github.com/curator/{slug}",
        stars=stars,
        **fields,
    )


def _projects(awesome_list, count, topics, *, prefix="project", **fields):
    for index in range(count):
        name = f"{prefix}-{index}"
        repository, _ = Repository.objects.get_or_create(
            full_name=f"{awesome_list.slug}/{name}",
            defaults={
                "owner": awesome_list.slug,
                "name": name,
                "url": f"https://github.com/{awesome_list.slug}/{name}",
                "topics": topics,
                **fields,
            },
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)


@pytest.mark.parametrize(
    ("q", "expected"),
    [
        ("Awesome linux apps", "linux app"),
        ("best list of games for android", "game android"),
        ("awesome-django", "django"),
        ("vinta/awesome-python", "vinta/awesome-python"),
        ("rust libraries", "rust library"),
        ("css", "css"),
        ("aws", "aws"),
        ("awesome", "awesome"),
        ("the best", "the best"),
        ('awesome "linux apps"', 'awesome "linux apps"'),
    ],
)
def test_list_query_keeps_the_subject(q, expected):
    assert list_query(q) == expected


@pytest.mark.parametrize(
    ("q", "expected"),
    [
        ("react native", ["react-native", "react-natives", "reactnative"]),
        ("Awesome games", ["games", "gamess", "game"]),
        ("best C# tools", ["csharp", "csharps"]),
        ("linux apps", ["linux", "linuxs"]),
        ("tools", ["tools", "toolss", "tool"]),
        ("https://github.com/a/b", []),
        ("awesome list", []),
        ("one two three four five", []),
    ],
)
def test_topic_candidates(q, expected):
    assert topic_candidates(q) == expected


@pytest.mark.django_db
def test_filler_and_plurals_do_not_hide_a_list():
    linux = _list("Awesome Linux Software", description="A list of Linux software.")
    for q in ("best linux softwares", "awesome linux", "list for linux", "awesome-linux"):
        assert list(awesome_list_search_queryset({"q": q})) == [linux], q


@pytest.mark.django_db
def test_list_search_starts_with_the_best_match_unless_sorted():
    popular = _list("Prompts", stars=180_000, description="Machine learning prompts")
    exact = _list("Awesome Machine Learning", stars=75_000, description="Frameworks")

    def names(**params):
        return list(awesome_list_search_queryset({"q": "machine learning", **params}))

    assert names() == names(sort="relevance") == [exact, popular]
    assert names(sort="stars") == [popular, exact]
    assert list(awesome_list_search_queryset({})) == [popular, exact]
    results = search_awesome_lists_payload(q="machine learning")["results"]
    assert [row["name"] for row in results] == ["Awesome Machine Learning", "Prompts"]


@pytest.mark.django_db
def test_short_and_generic_words_do_not_bring_unrelated_lists():
    def names(q):
        return [row.name for row in awesome_list_search_queryset({"q": q})]

    javascript = "Awesome Javascript"
    _list(javascript, stars=90, description="Browser libraries by category")
    _list("Awesome Testing", stars=80, description="Resources")
    _list("Awesome Design", stars=70, description="Resources")
    assert names("java") == [javascript]
    _list("Awesome Kotlin", stars=10, topics=["java"])
    _list("Awesome Go", stars=5)
    # The list that mentions the word comes before one that only contains its letters.
    assert names("java") == ["Awesome Kotlin", javascript]
    assert names("go") == ["Awesome Go"]
    assert names("test") == ["Awesome Testing"]
    assert names("design tools") == ["Awesome Design"]
    assert names("c++") == []
    # Few whole-word matches: matches inside words follow.
    _list("Awesome Cyber Security", stars=1)
    _list("Awesome Hacking", stars=99, topics=["cybersecurity"])
    assert names("cyber security") == ["Awesome Cyber Security", "Awesome Hacking"]
    _list("Awesome Rust", stars=60, description="Code and resources")
    assert names("rust libraries") == names("rust") == ["Awesome Rust"]


@pytest.mark.django_db
def test_topic_is_the_spelling_most_projects_use():
    tools = _list("Tools")
    _projects(tools, 3, ["vs-code"], prefix="dashed")
    _projects(tools, 4, ["vscode"], prefix="joined")
    assert best_topic("vs code extensions") == ""
    assert best_topic("vs code") == "vscode"
    assert best_topic("nothing like this") == ""


@pytest.mark.django_db
def test_lists_with_topic_counts_only_visible_projects_on_counted_lists():
    big, small, tiny = _list("Mac Apps"), _list("Terminal"), _list("Tiny")
    _projects(big, 5, ["linux"])
    _projects(big, 2, ["macos"], prefix="mac")
    _projects(big, 1, ["linux"], prefix="hidden", is_awesome_list_candidate=True)
    _projects(small, 3, ["linux", "cli"])
    _projects(tiny, 2, ["linux"])
    _projects(_list("Retired", is_active=False), 5, ["linux"])
    copied = _list("Copy")
    AwesomeList.objects.filter(pk=copied.pk).update(
        repo_full_name="Correia-jpv/fucking-awesome-mac"
    )
    _projects(copied, 5, ["linux"])

    found = lists_with_topic("linux apps")
    assert found["topic"] == "linux"
    assert [(row["awesome_list"], row["tagged"], row["total"]) for row in found["lists"]] == [
        (big, 5, 7),
        (small, 3, 3),
    ]
    assert [
        row["awesome_list"] for row in lists_with_topic("linux", exclude=[big.pk])["lists"]
    ] == [small]
    assert lists_with_topic("windows") is None


@pytest.mark.django_db
def test_directory_offers_lists_by_the_projects_inside_them(client):
    mac = _list("Mac Apps")
    _projects(mac, 3, ["linux"])
    url = reverse("repos:list")

    def page(**params):
        response = client.get(url, params)
        assert response.status_code == 200
        return unescape(re.sub(r"\s+", " ", response.content.decode()))

    html = page(q="linux software")
    assert "Lists with projects tagged “linux”" in html
    assert "3 of 3 projects" in html
    assert f'href="{mac.get_absolute_url()}?topic=linux"' in html
    assert "No list itself matches “linux software”." in html
    linked = client.get(mac.get_absolute_url(), {"topic": "linux"})
    assert linked.context["page_obj"].paginator.count == 3

    _list("Awesome Linux")
    html = page(q="linux")
    assert "More lists with projects tagged “linux”" in html
    assert "No list itself matches" not in html
    # A list that is already a result is not repeated, and age filters apply to lists only.
    assert "projects tagged" not in page(q="linux", min_age_years="1")
    for params in ({}, {"q": "unheard-of"}, {"sort": "recent"}):
        assert "projects tagged" not in page(**params)


@pytest.mark.django_db
def test_directory_tabs_name_the_default_order(client):
    _list("Awesome Python")
    url = reverse("repos:list")

    def tabs(**params):
        rows = client.get(url, params).context["list_sort_tabs"]
        return [tab["label"] for tab in rows][:2], [tab["url"] for tab in rows if tab["active"]]

    assert tabs() == (["Most starred", "Biggest"], [url])
    assert tabs(q="python") == (["Best match", "Most starred"], [f"{url}?q=python"])
    assert tabs(q="python", sort="stars")[1] == [f"{url}?q=python&sort=stars"]
    assert tabs(sort="relevance")[1] == [url]
    # An unknown order falls back to stars, and a search without a subject has no best match.
    assert tabs(q="python", sort="bogus")[1] == [f"{url}?q=python&sort=stars"]
    assert tabs(q="awesome") == (["Most starred", "Biggest"], [f"{url}?q=awesome"])
    assert client.get(url, {"q": "\x00python"}).status_code == 200


def test_list_readme_can_live_in_the_github_folder(monkeypatch):
    found = "https://raw.githubusercontent.com/lissy93/awesome-privacy/main/.github/README.md"

    def fetch_text(url, *, token=None):
        if url != found:
            raise RuntimeError("404 Not Found")
        return "# Awesome Privacy"

    monkeypatch.setattr(services, "fetch_json", lambda url, token=None: {"default_branch": "main"})
    monkeypatch.setattr(services, "fetch_text", fetch_text)
    readme, _ = services.fetch_awesome_readme("lissy93/awesome-privacy")
    assert readme == "# Awesome Privacy"
