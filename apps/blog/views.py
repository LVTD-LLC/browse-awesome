from django.http import Http404
from django.shortcuts import redirect, render

from apps.blog.services import (
    BEST_DESCRIPTION,
    BEST_TITLE,
    BLOG_DESCRIPTION,
    BLOG_TITLE,
    LEGACY_BLOG_TO_BEST_SLUGS,
    BlogPostNotFound,
    BlogPostValidationError,
    archive_testing_schema,
    best_index_schema,
    best_index_url,
    blog_breadcrumb_schema,
    blog_index_schema,
    blog_index_url,
    blog_post_schema,
    default_blog_image_url,
    django_dependency_schema,
    django_history_html,
    django_history_outline,
    django_history_schema,
    get_best_page,
    get_blog_post,
    json_ld,
    license_discovery_schema,
    list_best_pages,
    list_blog_posts,
    mcp_discovery_schema,
    repository_roundup_schema,
    repository_shortlist_schema,
)


def post_list(request):
    posts = list_blog_posts()
    return render(
        request,
        "blog/post_list.html",
        {
            "blog_title": BLOG_TITLE,
            "blog_description": BLOG_DESCRIPTION,
            "posts": posts,
            "canonical_url": blog_index_url(),
            "og_image_url": default_blog_image_url(),
            "schema_json": json_ld(blog_index_schema(posts)),
        },
    )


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
    pages = list_best_pages()
    return render(
        request,
        "blog/best_list.html",
        {
            "best_title": BEST_TITLE,
            "best_description": BEST_DESCRIPTION,
            "pages": pages,
            "canonical_url": best_index_url(),
            "og_image_url": default_blog_image_url(),
            "schema_json": json_ld(best_index_schema(pages)),
        },
    )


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
