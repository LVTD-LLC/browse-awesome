"""awesome_repos URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse, HttpResponseRedirect
from django.template.loader import render_to_string
from django.templatetags.static import static
from django.urls import include, path
from django.views.decorators.cache import cache_page
from django.views.generic import RedirectView, TemplateView

from apps.pages.indexnow_views import indexnow_key
from apps.pages.views import AccountSignupByPasskeyView, AccountSignupView
from awesome_repos.sitemaps import sitemaps

handler404 = "apps.pages.error_views.page_not_found"


def favicon(_request):
    return HttpResponseRedirect(static("brand/favicon-32.png"))


def llms_txt(_request):
    return HttpResponse(
        render_to_string("pages/llms.txt"), content_type="text/plain; charset=utf-8"
    )


def robots_txt(_request):
    site_url = settings.SITE_URL.rstrip("/")
    lines = [
        "User-agent: *",
        "Allow: /",
        # Repository detail pages are noindexed catalog records; keep crawlers
        # on guides, lists and the dated update pages instead.
        "Allow: /repos/$",
        "Allow: /repos/*/*/updates/",
        "Disallow: /repos/*/",
        # RSS files, many of them empty, took over half of Bing's fetches in a
        # December 2026 log sample. The update pages themselves stay crawlable.
        "Disallow: /repos/*/*/updates/*/feed.xml",
        # Filtered, sorted and paginated catalog views and tool results already
        # send noindex and canonicalize to the unfiltered page. Their topic,
        # sort and pair combinations took most crawler fetches. The /lists/
        # directory stays crawlable because its pages link to every list.
        "Disallow: /repos/?",
        "Disallow: /lists/*/?",
        "Disallow: /tools/compare-github-repositories/?",
        "Disallow: /tools/similar-github-repositories/?",
        "Disallow: /accounts/",
        f"Sitemap: {site_url}/sitemap.xml",
        "",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


urlpatterns = [
    path("admin/", admin.site.urls),
]

if settings.MFA_PASSKEY_SIGNUP_ENABLED:
    urlpatterns.append(
        path(
            "accounts/signup/passkey/",
            AccountSignupByPasskeyView.as_view(),
            name="account_signup_by_passkey",
        )
    )

urlpatterns += [
    # Override allauth signup with custom views.
    path("accounts/signup/", AccountSignupView.as_view(), name="account_signup"),
    path("accounts/", include("allauth.urls")),
    path("anymail/", include("anymail.urls")),
    path("uses", TemplateView.as_view(template_name="pages/uses.html"), name="uses"),
    path("api/", include("apps.api.urls")),
    path("blog/", include("apps.blog.urls")),
    path("best/", include("apps.blog.best_urls")),
    path("guides/", include("apps.blog.guides_urls")),
    path("favicon.ico", favicon, name="favicon"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("llms.txt", llms_txt, name="llms_txt"),
    path("indexnow-key.txt", indexnow_key, name="indexnow_key"),
    path("", include("apps.mcp_server.urls")),
    path("", include("apps.repos.urls")),
    path("", include("apps.pages.urls")),
    path("", include("apps.core.urls")),
    path(
        "sitemap.xml",
        cache_page(60 * 60, key_prefix="flat-sitemap-v1")(sitemap),
        {"sitemaps": sitemaps},
        name="sitemap",
    ),
    # Former per-section sitemaps now live in the single flat /sitemap.xml.
    path(
        "sitemap-<str:section>.xml",
        RedirectView.as_view(url="/sitemap.xml", permanent=True, query_string=False),
        name="legacy_sitemap_section",
    ),
]
