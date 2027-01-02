import csv
import json
import re
from datetime import datetime

import pytest
from django.apps import apps as django_apps
from django.conf import settings
from django.contrib.staticfiles import finders
from django.core.checks import run_checks
from django.test import override_settings
from django.urls import reverse

from apps.blog.markdown import render_blog_markdown
from apps.blog.services import (
    LEGACY_BLOG_TO_BEST_SLUGS,
    BlogPostValidationError,
    blog_post_schema,
    get_best_page,
    get_blog_post,
    json_ld,
    list_blog_posts,
)
from awesome_repos.sitemaps import BlogPostSitemap

pytestmark = pytest.mark.django_db


def test_published_history_probe_has_fixture_discovery_and_rendering(client):
    slug = "verify-django-history-write-paths"
    post = get_blog_post(slug)
    response = client.get(post.get_absolute_url())
    content = response_text(response)
    assert response.status_code == 200
    assert f'<link rel="canonical" href="{post.canonical_url}"' in content
    assert '<meta name="robots" content="index, follow"' in content
    assert "history-probe-title" in content
    assert "<table>" in content and "overflow-x-auto" in content
    assert "docs/examples/django-history" in content
    assert "QuerySet.update()" in content
    assert "docs/examples/django-history-postgres" in content
    assert "PostgreSQL 15.19" in content
    assert "Roll back the raw-SQL change" in content
    schemas = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL
        )
    ]
    assert any(schema.get("@type") == "BlogPosting" for schema in schemas)
    graph = next(schema["@graph"] for schema in schemas if "@graph" in schema)
    how_to = next(schema for schema in graph if schema["@type"] == "HowTo")
    assert len(how_to["step"]) == 6
    for number, step in enumerate(how_to["step"], start=1):
        assert f'<h2 id="history-step-{number}">{number}. {step["name"]}</h2>' in content
        assert f'href="#history-step-{number}"' in content
    assert post in BlogPostSitemap().items()
    assert BlogPostSitemap().lastmod(post) == post.updated_at
    assert f'href="{post.get_absolute_url()}"' in response_text(client.get(reverse("guides:index")))
    dependency_guide = client.get(
        reverse("blog:post_detail", kwargs={"slug": "find-django-github-projects"})
    )
    assert f'href="{post.get_absolute_url()}"' in response_text(dependency_guide)


@pytest.fixture
def blog_posts_dir(tmp_path, settings):
    settings.BLOG_POSTS_DIR = tmp_path
    settings.SITE_URL = "https://awesome.example"
    return tmp_path


def response_text(response):
    return response.content.decode()


def write_post(blog_posts_dir, slug, frontmatter, body):
    fields = "\n".join(f"{key}: {value}" for key, value in frontmatter.items())
    path = blog_posts_dir / f"{slug}.md"
    path.write_text(f"---\n{fields}\n---\n\n{body}\n", encoding="utf-8")
    return path


def test_render_blog_markdown_preserves_safe_code_and_table_attrs():
    rendered = render_blog_markdown(
        '<pre class="language-python hljs invalid$class" onclick="bad()">'
        '<code class="language-python" style="color:red">print("hi")</code>'
        "</pre>"
        '<table><tbody><tr><td align="center" onclick="bad()">Cell</td>'
        '<th align="diagonal">Head</th></tr></tbody></table>'
    )

    assert '<pre class="language-python hljs">' in rendered
    assert '<code class="language-python">' in rendered
    assert '<td align="center">' in rendered
    assert "<th>" in rendered
    assert "invalid$class" not in rendered
    assert "onclick" not in rendered
    assert "style=" not in rendered

    rendered_structure = render_blog_markdown("##### Deep\n\n###### Deeper\n\n---")
    assert "<h5>Deep</h5>" in rendered_structure
    assert "<h6>Deeper</h6>" in rendered_structure
    assert "<hr>" in rendered_structure


def test_guides_index_renders_empty_how_to_state(client, blog_posts_dir):
    response = client.get(reverse("guides:index"))

    assert response.status_code == 200
    content = response_text(response)
    assert "No how-to guides have been published yet." in content
    assert 'href="https://awesome.example/guides/"' in content


def test_blog_post_renders_markdown_and_frontmatter_metadata(client, blog_posts_dir):
    write_post(
        blog_posts_dir,
        "best-django-repositories",
        {
            "title": "Best Django repositories",
            "description": "A curated guide to Django repositories.",
            "published_at": "2026-07-03",
            "updated_at": "2026-07-04",
            "author": "Rasul Kireev",
            "seo_title": "Best Django Repositories - Awesome",
            "meta_description": "Find maintained Django repositories from awesome lists.",
            "keywords": "[Django, repository discovery]",
            "categories": "[Django]",
            "tags": "[pSEO, repository-discovery]",
            "image": "https://images.example/django.png",
            "image_alt": "Featured Django repositories",
        },
        "## Start here\n[Visit](https://example.com)\n<script>alert('x')</script>",
    )

    response = client.get(reverse("blog:post_detail", kwargs={"slug": "best-django-repositories"}))

    assert response.status_code == 200
    content = response_text(response)
    assert "<title>Best Django Repositories - Awesome</title>" in content
    assert (
        '<meta name="description" content="Find maintained Django repositories from awesome lists."'
        in content
    )
    assert (
        '<link rel="canonical" href="https://awesome.example/blog/best-django-repositories/"'
        in content
    )
    assert "<h2>Start here</h2>" in content
    assert 'href="https://example.com" rel="noopener noreferrer"' in content
    assert "alert('x')" not in content
    assert 'property="article:published_time" content="2026-07-03T00:00:00+00:00"' in content
    assert 'property="og:image" content="https://images.example/django.png"' in content
    assert 'name="twitter:site" content="@browseawesome"' in content
    assert 'property="og:image:type"' not in content
    assert "Featured Django repositories" in content
    assert '"@type": "BlogPosting"' in content
    assert '"datePublished": "2026-07-03T00:00:00+00:00"' in content
    assert "Django" in content
    assert "pSEO" in content
    schemas = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL
        )
    ]
    breadcrumbs = next(value for value in schemas if value.get("@type") == "BreadcrumbList")
    assert [item["item"] for item in breadcrumbs["itemListElement"]] == [
        "https://awesome.example/",
        "https://awesome.example/guides/",
        "https://awesome.example/blog/best-django-repositories/",
    ]


def test_blog_posts_are_sorted_by_publication_date(blog_posts_dir):
    write_post(
        blog_posts_dir,
        "older-post",
        {
            "title": "Older post",
            "description": "Older description.",
            "published_at": "2026-07-01",
        },
        "Older body.",
    )
    write_post(
        blog_posts_dir,
        "newer-post",
        {
            "title": "Newer post",
            "description": "Newer description.",
            "published_at": "2026-07-03",
        },
        "Newer body.",
    )

    assert [post.slug for post in list_blog_posts()] == ["newer-post", "older-post"]


def test_blog_index_skips_invalid_markdown_files(client, blog_posts_dir):
    write_post(
        blog_posts_dir,
        "valid-post",
        {
            "title": "Valid post",
            "description": "Valid description.",
            "published_at": "2026-07-03",
        },
        "Valid body.",
    )
    (blog_posts_dir / "invalid-post.md").write_text(
        "---\ntitle: Missing description\npublished_at: 2026-07-03\n---\n\nInvalid body.\n",
        encoding="utf-8",
    )

    response = client.get(reverse("guides:index"))

    assert response.status_code == 200
    content = response_text(response)
    assert "Valid post" in content
    assert "Invalid body" not in content


def test_blog_scans_skip_symlinks_outside_posts_dir(blog_posts_dir):
    write_post(
        blog_posts_dir,
        "valid-post",
        {
            "title": "Valid post",
            "description": "Valid description.",
            "published_at": "2026-07-03",
        },
        "Valid body.",
    )
    outside_dir = blog_posts_dir.parent / "outside"
    outside_dir.mkdir()
    outside_post = outside_dir / "outside-post.md"
    outside_post.write_text(
        "---\n"
        "title: Outside\n"
        "description: Outside description.\n"
        "published_at: 2026-07-03\n"
        "---\n\n"
        "Body.\n",
        encoding="utf-8",
    )
    (blog_posts_dir / "outside-post.md").symlink_to(outside_post)

    assert [post.slug for post in list_blog_posts()] == ["valid-post"]
    assert run_checks() == []


def test_blog_post_404s_when_markdown_file_is_missing(client, blog_posts_dir):
    response = client.get(reverse("blog:post_detail", kwargs={"slug": "missing-post"}))

    assert response.status_code == 404


def test_blog_post_404s_when_frontmatter_is_invalid(client, blog_posts_dir):
    (blog_posts_dir / "invalid-post.md").write_text(
        "---\n"
        "title: Invalid post\n"
        "description: Invalid description.\n"
        "published_at: not-a-date\n"
        "---\n\n"
        "Body.\n",
        encoding="utf-8",
    )

    response = client.get(reverse("blog:post_detail", kwargs={"slug": "invalid-post"}))

    assert response.status_code == 404


def test_published_posts_validate_before_static_assets_are_collected(settings, tmp_path):
    settings.DEBUG = False
    settings.STATIC_ROOT = tmp_path
    settings.STORAGES = {
        **settings.STORAGES,
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
        },
    }
    assert run_checks(app_configs=[django_apps.get_app_config("blog")]) == []


def test_blog_frontmatter_check_reports_missing_seo_fields(blog_posts_dir):
    (blog_posts_dir / "missing-description.md").write_text(
        "---\ntitle: Missing description\npublished_at: 2026-07-03\n---\n\nBody.\n",
        encoding="utf-8",
    )

    errors = run_checks()

    assert len(errors) == 1
    assert errors[0].id == "blog.E001"
    assert "missing required frontmatter: description" in errors[0].msg


def test_blog_frontmatter_check_respects_app_configs(blog_posts_dir):
    (blog_posts_dir / "missing-description.md").write_text(
        "---\ntitle: Missing description\npublished_at: 2026-07-03\n---\n\nBody.\n",
        encoding="utf-8",
    )

    assert run_checks(app_configs=[django_apps.get_app_config("pages")]) == []

    errors = run_checks(app_configs=[django_apps.get_app_config("blog")])
    assert len(errors) == 1
    assert errors[0].id == "blog.E001"


@override_settings(SITE_URL="https://awesome.example")
def test_blog_sitemap_uses_markdown_posts(blog_posts_dir):
    write_post(
        blog_posts_dir,
        "sitemap-post",
        {
            "title": "Sitemap post",
            "description": "Sitemap description.",
            "published_at": "2026-07-03",
            "updated_at": "2026-07-04",
        },
        "Sitemap body.",
    )

    sitemap = BlogPostSitemap()
    post = sitemap.items()[0]

    assert sitemap.location(post) == "/blog/sitemap-post/"
    assert sitemap.lastmod(post).isoformat() == "2026-07-04T00:00:00+00:00"


def test_blog_post_schema_uses_checked_in_markdown_content(blog_posts_dir):
    write_post(
        blog_posts_dir,
        "schema-post",
        {
            "title": "Schema post",
            "description": "Schema description.",
            "published_at": "2026-07-03",
        },
        "The article body comes from markdown.",
    )

    post = get_blog_post("schema-post")
    schema = json.loads(json_ld(blog_post_schema(post)))

    assert schema["headline"] == "Schema post"
    assert schema["url"] == "https://awesome.example/blog/schema-post/"
    assert schema["articleBody"] == "The article body comes from markdown."


def test_blog_post_reading_time_uses_rendered_plain_text(blog_posts_dir):
    noisy_url = "https://example.com/" + "/".join(f"token-{index}" for index in range(350))
    write_post(
        blog_posts_dir,
        "reading-time-post",
        {
            "title": "Reading time post",
            "description": "Reading time description.",
            "published_at": "2026-07-03",
        },
        f"[One visible word]({noisy_url})",
    )

    post = get_blog_post("reading-time-post")

    assert post.reading_time_minutes == 1


@pytest.mark.parametrize("author_type", ["Person", "Organization"])
def test_blog_author_schema_supports_people_and_editorial_teams(blog_posts_dir, author_type):
    write_post(
        blog_posts_dir,
        "editorial-post",
        {
            "title": "Editorial post",
            "description": "A guide.",
            "published_at": "2026-10-10",
            "author": "Browse Awesome Team",
            "author_type": author_type,
        },
        "Guide body.",
    )

    assert blog_post_schema(get_blog_post("editorial-post"))["author"] == {
        "@type": author_type,
        "name": "Browse Awesome Team",
    }


def test_blog_rejects_invalid_author_type(blog_posts_dir):
    write_post(
        blog_posts_dir,
        "invalid-author",
        {
            "title": "Invalid author",
            "description": "A guide.",
            "published_at": "2026-10-10",
            "author_type": "Product",
        },
        "Guide body.",
    )

    with pytest.raises(BlogPostValidationError, match="author_type must be Person or Organization"):
        get_blog_post("invalid-author")


@override_settings(SITE_URL="https://browseawesome.com")
def test_published_repository_shortlist_guide_renders_body_and_structured_data(client):
    path = reverse("blog:post_detail", kwargs={"slug": "how-to-shortlist-github-repositories"})
    response = client.get(path)

    assert response.status_code == 200
    content = response_text(response)
    assert '<link rel="canonical" href="https://browseawesome.com' + path + '"' in content
    assert '<meta name="robots" content="index, follow"' in content
    assert "How to shortlist GitHub repositories</h1>" in content
    assert "<table>" in content
    assert '<a href="/repos/' in content
    assert '<a href="/lists/' in content
    schemas = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL
        )
    ]
    article = next(value for value in schemas if value.get("@type") == "BlogPosting")
    assert article["author"] == {"@type": "Organization", "name": "Browse Awesome Team"}
    published_at = datetime.fromisoformat("2026-10-10T01:20:00+03:00")
    assert datetime.fromisoformat(article["datePublished"]) == published_at
    assert datetime.fromisoformat(article["dateModified"]) == datetime.fromisoformat(
        "2026-12-25T02:00:00+03:00"
    )
    assert article["articleBody"]
    graph = next(value["@graph"] for value in schemas if "@graph" in value)
    how_to = next(value for value in graph if value["@type"] == "HowTo")
    assert [step["name"] for step in how_to["step"]] == [
        "Define the job",
        "Build a shortlist",
        "Read the signals",
        "Check upstream evidence",
        "Test the smallest real use case",
    ]
    for number, step in enumerate(how_to["step"], start=1):
        assert f"<h2>{number}. {step['name']}</h2>" in content
    breadcrumbs = next(value for value in graph if value["@type"] == "BreadcrumbList")
    assert [item["item"] for item in breadcrumbs["itemListElement"]] == [
        "https://browseawesome.com/",
        "https://browseawesome.com/guides/",
        "https://browseawesome.com" + path,
    ]


@override_settings(SITE_URL="https://browseawesome.com")
@pytest.mark.parametrize(
    "slug",
    [
        "how-to-shortlist-github-repositories",
        "search-awesome-lists-with-mcp",
        "github-star-growth",
        "find-django-github-projects",
        "awesome-lists-audit",
        "python-cli-library-comparison",
        "how-to-check-if-a-github-repo-is-safe",
        "top-new-github-repositories-2026",
        "most-used-packages-github-projects",
        "python-pdf-library-comparison",
    ],
)
def test_published_guides_are_in_blog_sitemap(client, slug):
    response = client.get(reverse("sitemap"))

    assert response.status_code == 200
    assert f"<loc>https://browseawesome.com/blog/{slug}/</loc>" in response_text(response)


def test_awesome_lists_audit_publishes_results_faq_and_directory_link(client):
    path = reverse("blog:post_detail", kwargs={"slug": "awesome-lists-audit"})
    post = get_blog_post("awesome-lists-audit")
    response = client.get(path)
    content = response_text(response)

    assert response.status_code == 200
    assert "51,377" in content
    assert 'href="/lists/awesome-selfhosted/"' in content
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert [entry["name"] for entry in faq["mainEntity"]] == [question for question, _ in post.faq]
    assert f'href="{path}"' in response_text(client.get(reverse("repos:list")))


def test_python_cli_comparison_publishes_results_faq_and_inbound_links(client):
    path = reverse("blog:post_detail", kwargs={"slug": "python-cli-library-comparison"})
    post = get_blog_post("python-cli-library-comparison")
    response = client.get(path)
    content = response_text(response)

    assert response.status_code == 200
    assert "Could not consume arg: --replcas" in content
    assert 'href="/lists/awesome-python/"' in content
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert [entry["name"] for entry in faq["mainEntity"]] == [question for question, _ in post.faq]
    assert f'href="{path}"' in response_text(client.get(reverse("guides:index")))
    cli_guide = client.get(reverse("best:page_detail", kwargs={"slug": "modern-cli-tools"}))
    assert f'href="{path}"' in response_text(cli_guide)


def test_python_pdf_comparison_publishes_results_faq_and_inbound_links(client):
    slug = "python-pdf-library-comparison"
    path = reverse("blog:post_detail", kwargs={"slug": slug})
    post = get_blog_post(slug)
    content = response_text(client.get(path))

    assert "Pages with no text: [2]" in content
    assert 'href="/lists/awesome-python/"' in content
    assert 'href="/lists/awesome-ocr/"' in content
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert [entry["name"] for entry in faq["mainEntity"]] == [question for question, _ in post.faq]
    cli_comparison = reverse("blog:post_detail", kwargs={"slug": "python-cli-library-comparison"})
    for inbound in (reverse("guides:index"), cli_comparison):
        assert f'href="{path}"' in response_text(client.get(inbound))


def test_new_repositories_study_publishes_tables_faq_and_inbound_links(client):
    slug = "top-new-github-repositories-2026"
    path = reverse("blog:post_detail", kwargs={"slug": slug})
    post = get_blog_post(slug)
    content = response_text(client.get(path))

    assert 'href="https://github.com/morluto/rea"' in content
    assert 'href="https://github.com/storytold/photocraft"' in content
    assert 'id="the-25-biggest-new-projects-that-arent-ai-tools"' in content
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert [entry["name"] for entry in faq["mainEntity"]] == [question for question, _ in post.faq]
    ai_tools = reverse("best:page_detail", kwargs={"slug": "new-open-source-ai-tools"})
    for inbound in (reverse("landing"), reverse("guides:index"), ai_tools):
        assert f'href="{path}"' in response_text(client.get(inbound))


def test_package_usage_study_publishes_tables_data_file_faq_and_inbound_links(client):
    slug = "most-used-packages-github-projects"
    path = reverse("blog:post_detail", kwargs={"slug": slug})
    post = get_blog_post(slug)
    content = response_text(client.get(path))

    assert 'href="https://crates.io/crates/serde_json"' in content
    for anchor in re.findall(r'href="#([^"]+)"', content):
        assert f'id="{anchor}"' in content, anchor
    data_file = re.search(r'href="/static/(data/[^"]+\.csv)"', content).group(1)
    with open(finders.find(data_file), newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 7284
    assert rows[0]["package"] == "pytest"
    assert rows[0]["projects"] == "527"
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert [entry["name"] for entry in faq["mainEntity"]] == [question for question, _ in post.faq]
    new_repositories = reverse(
        "blog:post_detail", kwargs={"slug": "top-new-github-repositories-2026"}
    )
    for inbound in (reverse("landing"), reverse("guides:index"), new_repositories):
        assert f'href="{path}"' in response_text(client.get(inbound))


def test_repository_safety_guide_publishes_commands_faq_and_inbound_links(client):
    slug = "how-to-check-if-a-github-repo-is-safe"
    path = reverse("blog:post_detail", kwargs={"slug": slug})
    post = get_blog_post(slug)
    content = response_text(client.get(path))

    assert "npm install --ignore-scripts" in content
    assert "git ls-files | grep -E" in content
    assert 'href="/hidden-gems/"' in content
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert [entry["name"] for entry in faq["mainEntity"]] == [question for question, _ in post.faq]
    shortlist = reverse("blog:post_detail", kwargs={"slug": "how-to-shortlist-github-repositories"})
    for inbound in (reverse("landing"), reverse("hidden_gems"), reverse("guides:index"), shortlist):
        assert f'href="{path}"' in response_text(client.get(inbound))


@pytest.mark.parametrize("page_name", ["landing", "repos:search", "guides:index"])
def test_published_repository_shortlist_guide_has_discovery_links(client, page_name):
    response = client.get(reverse(page_name))

    assert response.status_code == 200
    assert 'href="/blog/how-to-shortlist-github-repositories/"' in response_text(response)


@override_settings(SITE_URL="https://browseawesome.com")
def test_published_mcp_search_guide_renders_body_and_metadata(client):
    path = reverse("blog:post_detail", kwargs={"slug": "search-awesome-lists-with-mcp"})
    response = client.get(path)

    assert response.status_code == 200
    content = response_text(response)
    canonical_url = "https://browseawesome.com" + path
    assert f'<link rel="canonical" href="{canonical_url}"' in content
    assert f'<meta property="og:url" content="{canonical_url}"' in content
    assert '<meta name="robots" content="index, follow"' in content
    assert "Search awesome lists with MCP</h1>" in content
    assert "https://browseawesome.com/mcp" in content
    assert "search_awesome_list_repositories" in content
    assert '<a href="/lists/' in content
    assert '<a href="/repos/' in content
    schemas = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL
        )
    ]
    article = next(value for value in schemas if value.get("@type") == "BlogPosting")
    assert article["author"] == {"@type": "Organization", "name": "Browse Awesome Team"}
    assert article["mainEntityOfPage"]["@id"] == canonical_url
    assert "search_awesome_list_repositories" in article["articleBody"]


@pytest.mark.parametrize("page_name", ["landing", "guides:index"])
def test_published_mcp_search_guide_has_discovery_links(client, page_name):
    response = client.get(reverse(page_name))

    assert response.status_code == 200
    assert 'href="/blog/search-awesome-lists-with-mcp/"' in response_text(response)


@override_settings(SITE_URL="https://browseawesome.com")
def test_published_star_growth_explainer_renders_metadata_without_howto(client):
    path = reverse("blog:post_detail", kwargs={"slug": "github-star-growth"})
    response = client.get(path)

    assert response.status_code == 200
    content = response_text(response)
    canonical_url = "https://browseawesome.com" + path
    assert f'<link rel="canonical" href="{canonical_url}"' in content
    assert f'<meta property="og:url" content="{canonical_url}"' in content
    assert '<meta name="robots" content="index, follow"' in content
    assert "GitHub star growth: read the baseline first</h1>" in content
    assert '<a href="/repos/' in content
    schemas = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL
        )
    ]
    article = next(value for value in schemas if value.get("@type") == "BlogPosting")
    assert article["author"] == {"@type": "Organization", "name": "Browse Awesome Team"}
    assert article["mainEntityOfPage"]["@id"] == canonical_url
    assert article["articleBody"]
    schema_types = {item.get("@type") for value in schemas for item in value.get("@graph", [value])}
    assert "HowTo" not in schema_types
    breadcrumbs = next(value for value in schemas if value.get("@type") == "BreadcrumbList")
    assert [item["item"] for item in breadcrumbs["itemListElement"]] == [
        "https://browseawesome.com/",
        "https://browseawesome.com/guides/",
        canonical_url,
    ]


@pytest.mark.parametrize(
    "source_path",
    ["/", "/guides/", "/blog/how-to-shortlist-github-repositories/"],
)
def test_published_star_growth_explainer_has_discovery_links(client, source_path):
    response = client.get(source_path)

    assert response.status_code == 200
    assert 'href="/blog/github-star-growth/"' in response_text(response)


@override_settings(SITE_URL="https://browseawesome.com")
def test_published_django_discovery_guide_renders_evidence_and_matching_schema(client):
    path = reverse("blog:post_detail", kwargs={"slug": "find-django-github-projects"})
    response = client.get(path)

    assert response.status_code == 200
    content = response_text(response)
    canonical_url = "https://browseawesome.com" + path
    assert f'<link rel="canonical" href="{canonical_url}"' in content
    assert '<meta name="robots" content="index, follow"' in content
    assert "Find GitHub projects using Django—then check the dependency</h1>" in content
    assert '<a href="/repos/?framework=django"' in content
    assert "<table>" in content
    assert 'aria-labelledby="django-dependency-title django-dependency-desc"' in content
    assert re.search(
        r'href="https://github\.com/[^/]+/[^/]+/blob/[0-9a-f]{40}/[^"#]*'
        r'(?:pyproject\.toml|setup\.cfg|requirements[^"#]*\.txt)',
        content,
    )
    schemas = [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL
        )
    ]
    article = next(value for value in schemas if value.get("@type") == "BlogPosting")
    assert article["mainEntityOfPage"]["@id"] == canonical_url
    assert article["author"] == {"@type": "Organization", "name": "Browse Awesome Team"}
    assert article["articleBody"]
    graph = next(value["@graph"] for value in schemas if "@graph" in value)
    assert {value["@type"] for value in graph} == {"HowTo", "BreadcrumbList"}
    how_to = next(value for value in graph if value["@type"] == "HowTo")
    assert [step["name"] for step in how_to["step"]] == [
        "Start with a discovery filter, not a verdict",
        "Open the original file and fix the revision",
        "Work through the factory_boy match",
        "Contrast a project dependency with an application decision",
    ]
    for number, step in enumerate(how_to["step"], start=1):
        assert step["position"] == number
        assert f"<h2>{number}. {step['name']}</h2>" in content
    breadcrumbs = next(value for value in graph if value["@type"] == "BreadcrumbList")
    assert [item["item"] for item in breadcrumbs["itemListElement"]] == [
        "https://browseawesome.com/",
        "https://browseawesome.com/guides/",
        canonical_url,
    ]


@pytest.mark.parametrize("source_path", ["/guides/", "/blog/how-to-shortlist-github-repositories/"])
def test_published_django_discovery_guide_has_editorial_links(client, source_path):
    response = client.get(source_path)

    assert response.status_code == 200
    assert 'href="/blog/find-django-github-projects/"' in response_text(response)


def _schema_blocks(content):
    return [
        json.loads(value)
        for value in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', content, flags=re.S
        )
    ]


BEST_PAGE_SLUGS = [
    "open-source-ai-agents",
    "open-source-ai-coding-agents",
    "underrated-open-source-ai-agents",
    "new-open-source-ai-agents",
    "open-source-ai-tools",
    "local-llm-tools",
    "open-source-elevenlabs-alternatives",
    "underrated-open-source-ai-tools",
    "new-open-source-ai-tools",
    "open-source-mcp-servers",
    "claude-code-skills",
    "claude-code-plugins",
    "zsh-plugins",
    "claude-code-memory",
    "modern-cli-tools",
    "self-hosted-google-photos-alternatives",
    "open-source-postman-alternatives",
]


@pytest.mark.parametrize("slug", BEST_PAGE_SLUGS)
def test_best_page_renders_scrollable_tables_faq_and_item_list(client, slug):
    post = get_best_page(slug)
    response = client.get(post.get_absolute_url())
    content = response_text(response)

    assert post.get_absolute_url() == f"/best/{slug}/"
    assert response.status_code == 200
    assert post.edition and "Refreshed monthly" in content
    assert "november-2026" not in post.content
    assert "blog-prose" in content and "[&_table]:overflow-x-auto" in content
    assert "Frequently asked questions" in content
    assert post.faq and post.featured_repositories
    for question, _answer in post.faq:
        assert question in content
    graph = next(block for block in _schema_blocks(content) if "@graph" in block)["@graph"]
    item_list = next(node for node in graph if node["@type"] == "ItemList")
    assert [item["item"]["name"] for item in item_list["itemListElement"]] == list(
        post.featured_repositories
    )
    for name in post.featured_repositories:
        assert f"https://github.com/{name}" in content
    faq = next(node for node in graph if node["@type"] == "FAQPage")
    assert len(faq["mainEntity"]) == len(post.faq)


def test_blog_prose_wraps_long_inline_code_on_small_screens():
    stylesheet = (settings.BASE_DIR / "frontend/src/styles/index.css").read_text()

    assert ".blog-prose :not(pre) > code { overflow-wrap: anywhere; }" in stylesheet


def test_blog_markdown_adds_heading_anchors_for_in_page_links():
    source = "### 1. owner/repo: what it does\n\n[Jump](#1-ownerrepo-what-it-does)"

    assert '<h3 id="1-ownerrepo-what-it-does">' in render_blog_markdown(
        source, heading_anchors=True
    )
    assert "<h3>1. owner/repo: what it does</h3>" in render_blog_markdown(source)


def test_blog_rejects_malformed_faq_and_repositories(blog_posts_dir):
    write_post(
        blog_posts_dir,
        "bad-roundup",
        {
            "title": "Bad",
            "description": "Bad roundup.",
            "published_at": "2026-07-03",
            "featured_repositories": "[not-a-repo]",
        },
        "Body",
    )
    with pytest.raises(BlogPostValidationError, match="featured_repositories"):
        get_blog_post("bad-roundup")


@pytest.mark.parametrize("old_slug,new_slug", sorted(LEGACY_BLOG_TO_BEST_SLUGS.items()))
def test_retired_blog_slugs_permanently_redirect_to_best_pages(client, old_slug, new_slug):
    response = client.get(f"/blog/{old_slug}/")

    assert response.status_code == 301
    assert response["Location"] == f"/best/{new_slug}/"
    assert get_best_page(new_slug)


def test_guides_index_lists_best_pages_and_how_tos_and_links_breadcrumbs(client):
    response = client.get(reverse("guides:index"))
    content = response_text(response)

    assert response.status_code == 200
    assert "<h1" in content and ">Guides</h1>" in content
    assert "Best open-source projects, updated monthly</h2>" in content
    assert "Find and vet repositories yourself</h2>" in content
    assert content.index('id="best"') < content.index('id="how-to"')
    for slug in BEST_PAGE_SLUGS:
        assert f'href="/best/{slug}/"' in content
        assert content.index(f'href="/best/{slug}/"') < content.index('id="how-to"')
    assert 'href="/blog/how-to-shortlist-github-repositories/"' in content
    for chip in ("AI agents", "Open-source AI", "Finding repos", "Evaluating repos"):
        assert f'data-topic="{chip}"' in content
    schema = next(
        block for block in _schema_blocks(content) if block.get("@type") == "CollectionPage"
    )
    urls = [item["url"] for item in schema["mainEntity"]["itemListElement"]]
    assert len(urls) == len(BEST_PAGE_SLUGS) + len(list_blog_posts())
    detail = response_text(client.get("/best/open-source-ai-agents/"))
    graph = next(block for block in _schema_blocks(detail) if "@graph" in block)["@graph"]
    breadcrumbs = next(node for node in graph if node["@type"] == "BreadcrumbList")
    assert breadcrumbs["itemListElement"][1]["name"] == "Guides"
    assert breadcrumbs["itemListElement"][1]["item"].endswith("/guides/")
    assert 'href="/guides/#best"' in detail
    article = next(block for block in _schema_blocks(detail) if block.get("@type") == "Article")
    assert article["dateModified"]


@pytest.mark.parametrize("old_index", ["/blog/", "/best/"])
def test_old_indexes_permanently_redirect_to_guides(client, old_index):
    response = client.get(old_index)

    assert response.status_code == 301
    assert response["Location"] == "/guides/"


def test_guides_index_is_in_sitemap_and_old_indexes_are_not(client):
    sitemap = response_text(client.get("/sitemap.xml"))

    assert "/guides/</loc>" in sitemap
    assert "/blog/</loc>" not in sitemap
    assert "/best/</loc>" not in sitemap
    for slug in BEST_PAGE_SLUGS:
        assert f"/best/{slug}/</loc>" in sitemap


def test_unknown_best_page_404s(client):
    assert client.get("/best/does-not-exist/").status_code == 404
