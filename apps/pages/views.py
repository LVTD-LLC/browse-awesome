import random

from allauth.account.views import SignupByPasskeyView, SignupView
from django.conf import settings
from django.contrib import messages
from django.core.cache import cache
from django.http import Http404
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import TemplateView
from django_q.tasks import async_task

from apps.blog.services import cached_best_pages
from apps.core.analytics import queue_track_event
from apps.pages.newsletter import NewsletterForm, enabled
from apps.repos.editorial import get_list_intro, list_intro_slugs
from apps.repos.explore import (
    LENSES,
    LENSES_BY_KEY,
    cached_lens_repository_ids,
    hidden_gem_queryset,
    order_by_id_position,
    random_repository_pool,
)
from apps.repos.models import AwesomeList, AwesomeListItem
from apps.repos.search_services import visible_awesome_list_item_count
from apps.repos.services import (
    annotate_repository_recent_growth_metrics,
    visible_repository_queryset,
)
from awesome_repos.utils import get_awesome_repos_logger

logger = get_awesome_repos_logger(__name__)


def landing_awesome_lists():
    """Return the active lists with a reviewed intro, most starred first."""
    key = "landing:lists:v1"
    entries = cache.get(key)
    if entries is None:
        awesome_lists = (
            AwesomeList.objects.filter(
                slug__in=list_intro_slugs(), is_active=True, is_disabled=False, is_archived=False
            )
            .annotate(indexed_repo_count=visible_awesome_list_item_count())
            .order_by("-stars", "slug")
        )
        entries = [
            {
                "name": awesome_list.name,
                "url": awesome_list.get_absolute_url(),
                "description": awesome_list.description,
                "indexed_repo_count": awesome_list.indexed_repo_count,
            }
            for awesome_list in awesome_lists
            if awesome_list.indexed_repo_count
            and get_list_intro(awesome_list.slug, awesome_list.repo_full_name)
        ]
        cache.set(key, entries, timeout=300)
    return entries


class LandingPageView(TemplateView):
    """Front door: a search box and three short shelves that hand off to the catalog."""

    template_name = "pages/landing-page.html"
    shelf_size = 6
    # Old homepage rankings live on as catalog lenses, so their links keep working.
    ranking_views = {"stars": "trending", "commits": "active", "growth": "trending"}
    legacy_search_param_names = frozenset(
        {
            "q",
            "mode",
            "list",
            "language",
            "topic",
            "generated_tag",
            "framework",
            "stack",
            "package_manager",
            "has_file",
            "min_stars",
            "updated_days",
            "unmaintained_days",
            "min_age_years",
            "min_velocity_percent",
            "min_star_growth_percent",
            "min_liability_percent",
            "archived",
            "ai_development",
            "sort",
            "sort_direction",
            "page",
            "view",
        }
    )

    def dispatch(self, request, *args, **kwargs):
        if self.legacy_search_param_names.intersection(request.GET):
            search_url = reverse("repos:search")
            return redirect(f"{search_url}?{request.GET.urlencode()}")
        if "category" in request.GET or "ranking" in request.GET:
            return self.redirect_legacy_ranking(request)
        return super().dispatch(request, *args, **kwargs)

    def redirect_legacy_ranking(self, request):
        view = self.ranking_views.get(request.GET.get("ranking", "stars"), "trending")
        category_slug = request.GET.get("category")
        if not category_slug:
            return redirect(f"{reverse('repos:search')}?view={view}", permanent=True)
        category = AwesomeList.objects.filter(
            slug=category_slug, is_active=True, is_disabled=False, is_archived=False
        ).first()
        if category is None:
            raise Http404("Unknown awesome list")
        return redirect(f"{category.get_absolute_url()}?view={view}", permanent=True)

    def trending_repositories(self):
        lens = LENSES_BY_KEY["trending"]
        ranked = annotate_repository_recent_growth_metrics(visible_repository_queryset())
        ids = cached_lens_repository_ids(
            lens,
            ranked.filter(stars_growth_7d__gt=0).order_by("-stars_growth_7d", "-stars"),
        )[: self.shelf_size]
        return list(order_by_id_position(ranked, ids)) if ids else []

    def hidden_gems(self):
        """A different handful on each visit, so the homepage rewards coming back."""
        pool = random_repository_pool(visible_repository_queryset())
        ids = random.sample(pool, min(self.shelf_size, len(pool)))
        return list(order_by_id_position(hidden_gem_queryset(visible_repository_queryset()), ids))

    def recent_repositories(self):
        """The newest described repository per list, so one bulk import can't fill the shelf."""
        described = visible_repository_queryset().exclude(description="")
        ids = cache.get("landing:recent:v1")
        if ids is None:
            newest_per_list = (
                AwesomeListItem.objects.filter(
                    awesome_list__is_active=True,
                    awesome_list__is_disabled=False,
                    awesome_list__is_archived=False,
                    repository__in=described,
                )
                .order_by("awesome_list_id", "-repository__created_at", "repository__full_name")
                .distinct("awesome_list_id")
                .values_list("repository__created_at", "repository_id")
            )
            newest = sorted(newest_per_list, reverse=True)
            ids = list(dict.fromkeys(pk for _created_at, pk in newest))[: self.shelf_size]
            cache.set("landing:recent:v1", ids, timeout=600)
        fields = ("owner", "name", "full_name", "description", "language", "stars", "created_at")
        return list(order_by_id_position(described.only(*fields), ids))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        totals = cache.get("landing:totals:v1")
        if totals is None:
            totals = {
                "repositories": visible_repository_queryset().count(),
                "lists": AwesomeList.objects.filter(is_active=True).count(),
            }
            cache.set("landing:totals:v1", totals, timeout=600)
        context.update(
            {
                "totals": totals,
                "lenses": LENSES,
                "trending_repositories": self.trending_repositories(),
                "hidden_gems": self.hidden_gems(),
                "recent_repositories": self.recent_repositories(),
                "landing_lists": landing_awesome_lists(),
                "best_guides": cached_best_pages(),
                "newsletter_enabled": enabled(),
                "newsletter_form": NewsletterForm(),
            }
        )

        if self.request.user.is_authenticated and settings.POSTHOG_API_KEY:
            user = self.request.user
            profile = getattr(user, "profile", None)
            if profile is not None:
                async_task(
                    "apps.core.tasks.try_create_posthog_alias",
                    profile_id=profile.id,
                    cookies=self.request.COOKIES,
                    source_function="LandingPageView - get_context_data",
                    group="Create Posthog Alias",
                )

        return context


class SignupTrackingMixin:
    tracking_source_name = "signup"

    def _track_signup(self):
        user = self.user
        profile = user.profile

        async_task(
            "apps.core.tasks.try_create_posthog_alias",
            profile_id=profile.id,
            cookies=self.request.COOKIES,
            source_function=f"{self.tracking_source_name} - form_valid",
            group="Create Posthog Alias",
        )

        queue_track_event(
            profile_id=profile.id,
            event_name="signup_completed",
            properties={
                "method": self.tracking_source_name,
            },
            source_function=f"{self.tracking_source_name} - form_valid",
        )

    def form_valid(self, form):
        response = super().form_valid(form)
        self._track_signup()
        return response


class AccountSignupView(SignupTrackingMixin, SignupView):
    # Email/password signup is disabled — GitHub OAuth is the only signup path.
    # The GET page still renders so it can show the "Sign up with GitHub" button,
    # but any POST (e.g. a hand-crafted email/password submission) is rejected.
    template_name = "account/signup.html"
    tracking_source_name = "AccountSignupView"

    def post(self, request, *args, **kwargs):
        messages.info(request, "Please sign up with GitHub.")
        return redirect("account_signup")


class AccountSignupByPasskeyView(SignupTrackingMixin, SignupByPasskeyView):
    template_name = "account/signup_by_passkey.html"
    tracking_source_name = "AccountSignupByPasskeyView"


class PrivacyPolicyView(TemplateView):
    template_name = "pages/privacy-policy.html"


class TermsOfServiceView(TemplateView):
    template_name = "pages/terms-of-service.html"
