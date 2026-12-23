from datetime import timedelta

import pytest
from django.core.cache import cache
from django.template import Context, Template
from django.urls import reverse
from django.utils import timezone

from apps.repos.explore import (
    HIDDEN_GEM_MAX_STARS,
    attach_repository_sparklines,
    build_sparkline,
    hidden_gem_queryset,
    html_excerpt,
    is_hidden_gem,
    language_mix,
    lens_params,
    render_readme_preview,
    resolve_lens,
)
from apps.repos.models import (
    AwesomeList,
    AwesomeListItem,
    AwesomeListSnapshot,
    NewsletterCadence,
    Repository,
    RepositoryNewsletterIssue,
    RepositorySnapshot,
)


@pytest.fixture(autouse=True)
def clear_cache():
    cache.clear()
    yield
    cache.clear()


def make_repository(full_name: str, **fields) -> Repository:
    owner, name = full_name.split("/")
    fields.setdefault("description", f"{name} description")
    fields.setdefault("github_pushed_at", timezone.now() - timedelta(days=3))
    return Repository.objects.create(
        full_name=full_name,
        owner=owner,
        name=name,
        url=f"https://github.com/{full_name}",
        **fields,
    )


def make_list(slug: str, **fields) -> AwesomeList:
    return AwesomeList.objects.create(
        name=slug.replace("-", " ").title(),
        slug=slug,
        source_url=f"https://github.com/example/{slug}",
        repo_full_name=f"example/{slug}",
        **fields,
    )


def test_unknown_view_falls_back_to_the_popular_lens():
    assert resolve_lens({"view": "nope"}).key == "popular"
    assert resolve_lens({}).key == "popular"
    assert resolve_lens({"view": "gems"}).key == "gems"


def test_lens_presets_never_override_what_the_visitor_chose():
    params = lens_params({"view": "gems", "max_stars": "500", "sort": "recent"})

    assert params["max_stars"] == "500"
    assert params["sort"] == "recent"
    assert params["archived"] == "no"
    assert lens_params({"view": "gems"})["max_stars"] == str(HIDDEN_GEM_MAX_STARS)


def test_sparkline_needs_two_points_and_reports_direction():
    assert build_sparkline([]) is None
    assert build_sparkline([10]) is None

    rising = build_sparkline([10, 12, 20])
    assert rising["trend"] == "up"
    assert rising["delta"] == 10
    assert rising["path"].startswith("M0")
    assert build_sparkline([20, 10])["trend"] == "down"
    assert build_sparkline([5, 5, 5])["trend"] == "flat"


def test_language_mix_folds_the_remainder_into_other():
    mix = language_mix(
        [{"name": "Python", "count": 6}, {"name": "Go", "count": 3}, {"name": "Zig", "count": 1}],
        total=10,
        limit=2,
    )

    assert [row["name"] for row in mix] == ["Python", "Go", ""]
    assert [row["percent"] for row in mix] == [60.0, 30.0, 10.0]
    assert language_mix([], total=0) == []


def test_html_excerpt_keeps_words_apart_across_block_tags():
    assert html_excerpt("<p>First.</p><h2>Second</h2><ul><li>Third &amp; last</li></ul>") == (
        "First. Second Third & last"
    )


@pytest.mark.django_db
def test_sparkline_uses_captures_older_than_a_month():
    repository = make_repository("acme/slow-refresh", stars=130)
    for days_ago, stars in ((80, 100), (45, 115), (120, 1)):
        RepositorySnapshot.objects.create(
            repository=repository,
            captured_at=timezone.now() - timedelta(days=days_ago),
            stars=stars,
        )

    [annotated] = attach_repository_sparklines([repository])

    assert annotated.sparkline["delta"] == 30
    assert annotated.sparkline_days == 90


@pytest.mark.django_db
def test_readme_preview_strips_unsafe_markup_and_resolves_relative_links():
    repository = make_repository(
        "acme/widget",
        default_branch="main",
        readme=(
            "# Widget\n\n"
            "[![badge](https://img.shields.io/x.svg)](https://ci.example.com)\n\n"
            "<script>alert(1)</script>\n\n"
            '<img src="https://example.com/logo.png" onerror="alert(2)">\n\n'
            "Read the [guide](docs/guide.md), jump to [usage](#usage) or "
            "[visit](https://example.com/page).\n\n"
            "[bad](javascript:alert(3))\n\n"
            '<a href="javascript://%0aalert(4)">worse</a> <a href="//cdn.example.com/x">cdn</a>\n'
        ),
    )

    html = render_readme_preview(repository)

    assert "<h1>Widget</h1>" in html
    assert "<script" not in html and "alert(1)" not in html
    assert "<img" not in html and "onerror" not in html
    assert 'href="javascript:' not in html
    assert 'href="https://cdn.example.com/x"' in html
    assert 'href="https://github.com/acme/widget/blob/main/docs/guide.md"' in html
    assert 'href="https://github.com/acme/widget#usage"' in html
    assert 'href="https://example.com/page"' in html
    assert "nofollow" in html
    assert "ci.example.com" not in html


@pytest.mark.django_db
def test_readme_preview_is_empty_without_renderable_text():
    assert render_readme_preview(make_repository("acme/empty", readme="")) == ""
    assert (
        render_readme_preview(
            make_repository("acme/badges", readme="![logo](https://example.com/logo.png)")
        )
        == ""
    )


@pytest.mark.django_db
def test_hidden_gem_requires_curator_consensus_low_stars_and_recent_activity():
    repository = make_repository("acme/gem", stars=400)
    repository.awesome_count = 2
    assert is_hidden_gem(repository)

    repository.awesome_count = 1
    assert not is_hidden_gem(repository)

    repository.awesome_count = 3
    repository.stars = HIDDEN_GEM_MAX_STARS + 1
    assert not is_hidden_gem(repository)

    repository.stars = 400
    repository.github_pushed_at = timezone.now() - timedelta(days=400)
    assert not is_hidden_gem(repository)

    repository.github_pushed_at = timezone.now()
    repository.is_archived = True
    assert not is_hidden_gem(repository)


@pytest.mark.django_db
def test_gems_lens_ranks_small_active_repositories_by_list_mentions(client):
    first, second = make_list("awesome-one"), make_list("awesome-two")
    consensus = make_repository("acme/consensus", stars=300)
    solo = make_repository("acme/solo", stars=2500)
    make_repository("acme/famous", stars=90000)
    make_repository("acme/stale", stars=300, github_pushed_at=timezone.now() - timedelta(days=700))
    make_repository("acme/archived", stars=300, is_archived=True)
    for awesome_list in (first, second):
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=consensus)
    AwesomeListItem.objects.create(awesome_list=first, repository=solo)

    response = client.get(reverse("repos:search"), {"view": "gems"})

    assert response.status_code == 200
    assert [repo.full_name for repo in response.context["repositories"]] == [
        "acme/consensus",
        "acme/solo",
    ]
    assert response.context["lens"].key == "gems"
    assert b"Hidden gem</span>" in response.content
    assert b'name="view" value="gems"' in response.content
    # Presets are not shown as removable chips because the visitor did not set them.
    assert response.context["active_repository_filters"] == []


@pytest.mark.django_db
def test_max_stars_and_created_days_filters(client):
    make_repository(
        "acme/new-small", stars=100, github_created_at=timezone.now() - timedelta(days=30)
    )
    make_repository(
        "acme/old-small", stars=100, github_created_at=timezone.now() - timedelta(days=900)
    )
    make_repository("acme/new-big", stars=9000, github_created_at=timezone.now())

    capped = client.get(reverse("repos:search"), {"max_stars": "500"})
    assert {repo.full_name for repo in capped.context["repositories"]} == {
        "acme/new-small",
        "acme/old-small",
    }
    assert b"Max stars: 500" in capped.content

    recent = client.get(reverse("repos:search"), {"view": "new"})
    assert [repo.full_name for repo in recent.context["repositories"]] == [
        "acme/new-big",
        "acme/new-small",
    ]


@pytest.mark.django_db
def test_trending_lens_ranks_by_weekly_star_gain_and_shows_it(client):
    fast = make_repository("acme/fast", stars=1500)
    slow = make_repository("acme/slow", stars=90000)
    make_repository("acme/untracked", stars=500000)
    for repository, baseline in ((fast, 1000), (slow, 89990)):
        RepositorySnapshot.objects.create(
            repository=repository,
            captured_at=timezone.now() - timedelta(days=3),
            stars=baseline,
        )

    response = client.get(reverse("repos:search"), {"view": "trending"})

    assert [repo.full_name for repo in response.context["repositories"]] == [
        "acme/fast",
        "acme/slow",
    ]
    assert response.context["headline_metric"] == "stars_growth_7d"
    assert b"+500 <small>stars in 7 days</small>" in response.content

    # The ranking is cached, but hidden repositories still drop out immediately.
    fast.is_awesome_list_candidate = True
    fast.save(update_fields=["is_awesome_list_candidate"])
    cached = client.get(reverse("repos:search"), {"view": "trending"})
    assert [repo.full_name for repo in cached.context["repositories"]] == ["acme/slow"]


@pytest.mark.django_db
def test_trending_lens_without_history_falls_back_to_the_catalog(client):
    make_repository("acme/untracked", stars=10)

    response = client.get(reverse("repos:search"), {"view": "trending"})

    assert [repo.full_name for repo in response.context["repositories"]] == ["acme/untracked"]


@pytest.mark.django_db
def test_lens_tabs_keep_the_search_but_reset_the_previous_sort(client):
    make_repository("acme/widget", language="Python")

    response = client.get(
        reverse("repos:search"),
        {"q": "widget", "language": "Python", "sort": "forks", "view": "gems", "page": "1"},
    )

    urls = {tab["lens"].key: tab["url"] for tab in response.context["lens_tabs"]}
    assert urls["popular"] == "/repos/?q=widget&language=Python"
    assert urls["trending"] == "/repos/?q=widget&language=Python&view=trending"
    assert [tab["lens"].key for tab in response.context["lens_tabs"] if tab["active"]] == ["gems"]


@pytest.mark.django_db
def test_search_page_offers_language_and_topic_facets(client):
    make_repository("acme/one", language="Python", topics=["cli"])
    make_repository("acme/two", language="Python", topics=["cli", "http"])
    make_repository("acme/three", language="Go")

    response = client.get(reverse("repos:search"))

    assert response.context["facets"]["languages"][:2] == [
        {"name": "Python", "count": 2},
        {"name": "Go", "count": 1},
    ]
    assert response.context["facets"]["topics"][0] == {"name": "cli", "count": 2}
    assert b'href="/repos/?language=Python"' in response.content
    assert b'href="/repos/?topic=cli"' in response.content
    assert b"data-explore-facets" in response.content
    assert b"data-explore-facets" not in client.get(reverse("repos:search"), {"q": "x"}).content


@pytest.mark.django_db
def test_random_repository_redirects_to_a_visible_hidden_gem(client):
    first, second = make_list("awesome-one"), make_list("awesome-two")
    gem = make_repository("acme/gem", stars=400)
    make_repository("acme/famous", stars=90000)
    for awesome_list in (first, second):
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=gem)

    response = client.get(reverse("repos:random"))

    assert response.status_code == 302
    assert response["Location"] == "/repos/acme/gem/"
    assert response["Cache-Control"] == "no-store"


@pytest.mark.django_db
def test_random_repository_without_a_catalog_goes_to_search(client):
    response = client.get(reverse("repos:random"))

    assert response.status_code == 302
    assert response["Location"] == reverse("repos:search")


@pytest.mark.django_db
def test_list_directory_previews_top_repositories_and_languages(client):
    awesome_list = make_list("awesome-python", stars=10)
    empty_list = make_list("awesome-empty", stars=5)
    for index, language in enumerate(["Python", "Python", "Python", "Go"]):
        repository = make_repository(
            f"acme/repo-{index}", stars=(index + 1) * 100, language=language
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    hidden = make_repository("acme/hidden", stars=99999, is_awesome_list_candidate=True)
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=hidden)

    response = client.get(reverse("repos:list"))

    lists = {item.slug: item for item in response.context["awesome_lists"]}
    assert [repo["name"] for repo in lists[awesome_list.slug].preview_repositories] == [
        "repo-3",
        "repo-2",
        "repo-1",
    ]
    assert [
        (row["name"], row["percent"]) for row in lists[awesome_list.slug].preview_languages
    ] == [
        ("Python", 75.0),
        ("Go", 25.0),
    ]
    assert lists[empty_list.slug].preview_repositories == []
    assert b'href="/repos/acme/repo-3/"' in response.content
    assert b"acme/hidden" not in response.content
    assert [tab["label"] for tab in response.context["list_sort_tabs"] if tab["active"]] == [
        "Most starred"
    ]


@pytest.mark.django_db
def test_list_detail_supports_lenses_and_shows_language_mix(client):
    awesome_list, other = make_list("awesome-python"), make_list("awesome-other")
    gem = make_repository("acme/gem", stars=400, language="Python")
    famous = make_repository("acme/famous", stars=90000, language="Go")
    for repository in (gem, famous):
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)
    AwesomeListItem.objects.create(awesome_list=other, repository=gem)

    response = client.get(awesome_list.get_absolute_url(), {"view": "gems"})

    assert [repo.full_name for repo in response.context["page_obj"]] == ["acme/gem"]
    assert [row["name"] for row in response.context["language_mix"]] == ["Go", "Python"]
    assert b"data-language-mix" in response.content
    assert b'href="?language=Python"' in response.content
    urls = {tab["lens"].key: tab["url"] for tab in response.context["lens_tabs"]}
    assert urls["trending"] == "/lists/awesome-python/?view=trending"


@pytest.mark.django_db
def test_repository_detail_shows_readme_owner_repositories_and_lists(client):
    awesome_list = make_list("awesome-python", stars=1234)
    repository = make_repository("acme/widget", readme="# Widget\n\nA tiny widget.", stars=10)
    sibling = make_repository("acme/gadget", stars=50)
    make_repository("other/thing", stars=5)
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repository)

    response = client.get(repository.get_absolute_url())

    assert response.status_code == 200
    assert response.context["more_from_owner"] == [sibling]
    assert "A tiny widget." in response.context["readme_preview_html"]
    assert b"data-readme-preview" in response.content
    assert b"More from acme" in response.content
    assert b'href="/repos/acme/gadget/"' in response.content
    assert b">Appears on<" in response.content
    assert awesome_list.get_absolute_url().encode() in response.content


def publish_issue(repository, *, cadence, start, title, html="<p>Body</p>"):
    return RepositoryNewsletterIssue.objects.create(
        repository=repository,
        cadence=cadence,
        period_start=start,
        period_end=start + timedelta(days=6),
        slug=start.isoformat(),
        title=title,
        content_html=html,
        commit_count=3,
        published_at=timezone.now(),
    )


@pytest.mark.django_db
def test_updates_index_leads_with_the_latest_published_issues(client):
    repository = make_repository("acme/widget")
    archived = make_repository("acme/archived", is_archived=True)
    today = timezone.now().date()
    issue = publish_issue(
        repository,
        cadence=NewsletterCadence.WEEKLY,
        start=today - timedelta(days=7),
        title="Widget weekly",
        html="<p>Faster startup.</p><h2>Fixes</h2>",
    )
    publish_issue(
        archived, cadence=NewsletterCadence.WEEKLY, start=today - timedelta(days=7), title="Old"
    )
    RepositoryNewsletterIssue.objects.create(
        repository=repository,
        cadence=NewsletterCadence.MONTHLY,
        period_start=today - timedelta(days=40),
        period_end=today - timedelta(days=10),
        slug="draft",
        title="Draft",
    )

    response = client.get(reverse("repos:updates_index"))

    assert response.context["latest_issues"] == [issue]
    assert response.context["latest_issues"][0].excerpt == "Faster startup. Fixes"
    assert b"Latest dispatches" in response.content
    assert b"Widget weekly" in response.content
    assert b"Draft" not in response.content


@pytest.mark.django_db
def test_repository_updates_filter_by_cadence_and_link_neighbours(client):
    repository = make_repository("acme/widget")
    today = timezone.now().date()
    older = publish_issue(
        repository, cadence=NewsletterCadence.WEEKLY, start=today - timedelta(days=21), title="One"
    )
    middle = publish_issue(
        repository, cadence=NewsletterCadence.WEEKLY, start=today - timedelta(days=14), title="Two"
    )
    newer = publish_issue(
        repository, cadence=NewsletterCadence.WEEKLY, start=today - timedelta(days=7), title="Three"
    )
    monthly = publish_issue(
        repository, cadence=NewsletterCadence.MONTHLY, start=today - timedelta(days=40), title="M"
    )
    url = reverse("repos:newsletter_issue_list", kwargs={"owner": "acme", "name": "widget"})

    everything = client.get(url)
    assert set(everything.context["issues"]) == {older, middle, newer, monthly}
    filtered = client.get(url, {"cadence": "monthly"})
    assert list(filtered.context["issues"]) == [monthly]
    assert filtered["X-Robots-Tag"] == "noindex, follow"
    assert "X-Robots-Tag" not in everything
    assert len(client.get(url, {"cadence": "bogus"}).context["issues"]) == 4

    detail = client.get(middle.get_absolute_url())
    assert detail.context["previous_issue"] == older
    assert detail.context["next_issue"] == newer
    assert older.get_absolute_url().encode() in detail.content
    assert client.get(newer.get_absolute_url()).context["next_issue"] is None


@pytest.mark.django_db
def test_liked_page_suggests_hidden_gems_until_something_is_saved(auth_client):
    first, second = make_list("awesome-one"), make_list("awesome-two")
    gem = make_repository("acme/gem", stars=400)
    for awesome_list in (first, second):
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=gem)

    response = auth_client.get(reverse("repos:liked"))

    assert response.context["suggested_repositories"] == [gem]
    assert b"Hidden gems to start with" in response.content
    assert [tab["label"] for tab in response.context["liked_sort_tabs"] if tab["active"]] == [
        "Recently liked"
    ]


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, "0"),
        (999, "999"),
        (1234, "1.2k"),
        (15300, "15.3k"),
        (153000, "153k"),
        (999999, "1M"),
        (1260000, "1.3M"),
        (None, "–"),
    ],
)
def test_compact_number(value, expected):
    rendered = Template("{% load catalog_tags %}{{ value|compact_number }}").render(
        Context({"value": value})
    )
    assert rendered == expected


def test_ago_and_language_color_filters():
    now = timezone.now()
    template = Template(
        "{% load catalog_tags %}{{ recent|ago }}|{{ months|ago }}|{{ years|ago }}|"
        "{{ missing|ago }}|{{ 'Python'|language_color }}|{{ 'Nope'|language_color }}"
    )

    rendered = template.render(
        Context(
            {
                "recent": now - timedelta(days=3, hours=1),
                "months": now - timedelta(days=95),
                "years": now - timedelta(days=800),
                "missing": None,
            }
        )
    )

    assert rendered == "3d ago|3mo ago|2.2y ago||#3572A5|#8a988f"


@pytest.mark.django_db
def test_list_page_offers_repo_count_chart_once_two_scans_exist(client):
    awesome_list = make_list("awesome-python", stars=10, readme_repository_count=120)
    for days_ago, count in ((30, 100), (1, 120)):
        AwesomeListSnapshot.objects.create(
            awesome_list=awesome_list,
            captured_at=timezone.now() - timedelta(days=days_ago),
            stars=10,
            readme_repository_count=count,
        )

    response = client.get(awesome_list.get_absolute_url())

    assert response.context["list_history_has_repo_counts"] is True
    assert b'data-chart-metric="repos"' in response.content
    assert b'"repos": 100' in response.content
    assert b'"repos": 120' in response.content


@pytest.mark.django_db
def test_hidden_gem_pool_excludes_repositories_on_a_single_list(client):
    only_list = make_list("awesome-one")
    solo = make_repository("acme/solo", stars=400)
    AwesomeListItem.objects.create(awesome_list=only_list, repository=solo)

    assert list(hidden_gem_queryset(Repository.objects.all())) == []


@pytest.mark.django_db
def test_account_menu_holds_personal_links_and_theme_switch(auth_client):
    client = auth_client
    signed_in = auth_client.get(reverse("repos:search")).content.decode()
    menu = signed_in[signed_in.index("data-user-menu") :]

    for name in ("repos:liked", "repos:starred", "settings"):
        assert f'href="{reverse(name)}"' in menu
    assert 'data-theme-set="system"' in menu
    assert "Sign out" in menu

    client.logout()
    anonymous = client.get(reverse("repos:search")).content.decode()
    assert "data-user-menu" not in anonymous
    assert ">Discover<" not in anonymous
    assert "data-theme-toggle" in anonymous


@pytest.mark.django_db
def test_settings_page_has_sections_and_theme_choice(auth_client):
    content = auth_client.get(reverse("settings")).content.decode()

    for anchor in ("account", "github", "updates", "appearance", "agents", "danger"):
        assert f'href="#{anchor}"' in content
        assert f'id="{anchor}"' in content
    for choice in ("light", "dark", "system"):
        assert f'data-theme-set="{choice}"' in content
