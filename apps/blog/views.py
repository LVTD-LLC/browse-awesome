from django.http import Http404
from django.shortcuts import redirect, render

from apps.blog.services import (
    GUIDES_BEST_HEADING,
    GUIDES_BEST_INTRO,
    GUIDES_DESCRIPTION,
    GUIDES_HOWTO_HEADING,
    GUIDES_HOWTO_INTRO,
    GUIDES_INTRO,
    GUIDES_TITLE,
    LEGACY_BLOG_TO_BEST_SLUGS,
    BlogPostNotFound,
    BlogPostValidationError,
    archive_testing_schema,
    blog_breadcrumb_schema,
    blog_post_schema,
    default_blog_image_url,
    django_dependency_schema,
    django_history_html,
    django_history_outline,
    django_history_schema,
    get_best_page,
    get_blog_post,
    guide_topics,
    guides_index_schema,
    guides_index_url,
    json_ld,
    license_discovery_schema,
    list_best_pages,
    list_blog_posts,
    mcp_discovery_schema,
    repository_roundup_schema,
    repository_shortlist_schema,
)


def guides_index(request):
    best_pages = list_best_pages()
    posts = list_blog_posts()
    return render(
        request,
        "blog/guides_index.html",
        {
            "guides_title": GUIDES_TITLE,
            "guides_description": GUIDES_DESCRIPTION,
            "guides_intro": GUIDES_INTRO,
            "best_heading": GUIDES_BEST_HEADING,
            "best_intro": GUIDES_BEST_INTRO,
            "howto_heading": GUIDES_HOWTO_HEADING,
            "howto_intro": GUIDES_HOWTO_INTRO,
            "best_pages": best_pages,
            "best_topics": guide_topics(best_pages),
            "posts": posts,
            "howto_topics": guide_topics(posts),
            "topics": guide_topics(best_pages, posts),
            "canonical_url": guides_index_url(),
            "og_image_url": default_blog_image_url(),
            "schema_json": json_ld(guides_index_schema(best_pages, posts)),
        },
    )


def post_list(request):
    # /blog/ and /best/ were merged into /guides/; article URLs are unchanged.
    return redirect("guides:index", permanent=True)


def post_detail(request, slug):
    if slug in LEGACY_BLOG_TO_BEST_SLUGS:
        return redirect("best:page_detail", slug=LEGACY_BLOG_TO_BEST_SLUGS[slug], permanent=True)
    try:
        post = get_blog_post(slug)
    except (BlogPostNotFound, BlogPostValidationError) as exc:
        raise Http404("Blog post not found") from exc

    return render(
        request,
        "blog/post_detail.html",
        {
            "post": post,
            "history_outline": django_history_outline()
            if post.slug == "verify-django-history-write-paths"
            else [],
            "post_html": django_history_html(post)
            if post.slug == "verify-django-history-write-paths"
            else post.html,
            "canonical_url": post.canonical_url,
            "schema_json": json_ld(blog_post_schema(post)),
            "supplementary_schema_json": (
                json_ld(repository_shortlist_schema(post))
                if post.slug == "how-to-shortlist-github-repositories"
                else json_ld(mcp_discovery_schema(post))
                if post.slug == "search-awesome-lists-with-mcp"
                else json_ld(archive_testing_schema(post))
                if post.slug == "test-saved-webpages-offline"
                else json_ld(django_dependency_schema(post))
                if post.slug == "find-django-github-projects"
                else json_ld(license_discovery_schema(post))
                if post.slug == "filter-github-repositories-by-license"
                else json_ld(django_history_schema(post))
                if post.slug == "verify-django-history-write-paths"
                else json_ld(repository_roundup_schema(post))
                if post.faq or post.featured_repositories
                else json_ld(blog_breadcrumb_schema(post))
            ),
        },
    )


def best_list(request):
    return redirect("guides:index", permanent=True)


def best_detail(request, slug):
    try:
        page = get_best_page(slug)
    except (BlogPostNotFound, BlogPostValidationError) as exc:
        raise Http404("Page not found") from exc

    return render(
        request,
        "blog/post_detail.html",
        {
            "post": page,
            "history_outline": [],
            "post_html": page.html,
            "canonical_url": page.canonical_url,
            "schema_json": json_ld(blog_post_schema(page)),
            "supplementary_schema_json": json_ld(repository_roundup_schema(page)),
        },
    )
