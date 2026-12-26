import time
from datetime import timedelta

import pytest
from allauth.account.models import EmailAddress
from allauth.mfa.models import Authenticator
from allauth.mfa.recovery_codes.internal.auth import RecoveryCodes
from allauth.socialaccount.models import SocialAccount
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.core.cache import cache
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone

from apps.core.models import HighlightedRepoPurchase
from apps.repos.models import AwesomeList, AwesomeListItem, Repository, RepositorySnapshot

pytestmark = pytest.mark.django_db


def assert_ad_free_layout(content):
    assert "data-page-content" in content
    assert "data-ad-rail" not in content
    assert "data-sponsor-modal" not in content
    assert "data-highlighted-repo-modal" not in content


def test_side_ad_slot_default_sponsor_email():
    content = render_to_string(
        "components/side_ad_slot.html",
        {
            "slot_id": "test-slot",
            "position": "Test rail",
            "headline": "Sponsor Awesome",
            "body": "Reach developers browsing curated GitHub projects.",
            "cta": "Reserve",
        },
    )

    assert "mailto:rasul@lvtd.dev?subject=Sponsor%20Browse%20Awesome" in content


def test_404_uses_awesome_list_copy(client, settings):
    settings.DEBUG = False

    response = client.get("/this-page-is-not-in-the-catalog/")

    assert response.status_code == 404
    content = response.content.decode()
    assert "This page didn’t make the awesome list." in content
    assert "Try the catalog. It has better links." in content


def test_landing_shelves_hand_off_to_catalog_lenses(client):
    cache.clear()
    first = AwesomeList.objects.create(
        name="CLI tools", slug="cli", source_url="https://github.com/example/cli"
    )
    second = AwesomeList.objects.create(
        name="Terminal", slug="terminal", source_url="https://github.com/example/terminal"
    )
    baseline_at = timezone.now() - timedelta(days=6)

    def project(name, baseline, gain, *, lists=(), captured_at=baseline_at, **fields):
        repo = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
            description=f"{name} description",
            stars=baseline + gain,
            github_pushed_at=timezone.now(),
            **fields,
        )
        RepositorySnapshot.objects.create(repository=repo, captured_at=captured_at, stars=baseline)
        for awesome_list in lists:
            AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repo)
        return repo

    popular = project("popular", 100000, 50)
    rising = project("rising", 500, 150, lists=(first, second))
    project("expired", 5, 2000, captured_at=timezone.now() - timedelta(days=8))
    project("flat", 70, 0)

    response = client.get(reverse("landing"))

    assert response.status_code == 200
    assert response.context["trending_repositories"] == [rising, popular]
    assert response.context["hidden_gems"] == [rising]
    assert response.context["recent_repositories"] == [rising]
    assert response.context["totals"] == {"repositories": 4, "lists": 2}
    content = response.content.decode()
    assert "+150" in content
    for view in ("trending", "gems", "new", "active", "curated"):
        assert f'href="/repos/?view={view}"' in content
    assert 'name="category"' not in content
    assert_ad_free_layout(content)

    # A repository hidden after the ranking was cached drops out immediately.
    rising.is_awesome_list_candidate = True
    rising.save()
    assert client.get(reverse("landing")).context["trending_repositories"] == [popular]
    cache.clear()


def test_landing_recent_shelf_takes_one_repository_per_list(client):
    cache.clear()
    big = AwesomeList.objects.create(
        name="Big", slug="big", source_url="https://github.com/example/big"
    )
    small = AwesomeList.objects.create(
        name="Small", slug="small", source_url="https://github.com/example/small"
    )
    hidden = AwesomeList.objects.create(
        name="Hidden",
        slug="hidden",
        source_url="https://github.com/example/hidden",
        is_active=False,
    )
    now = timezone.now()

    def project(name, awesome_list, minutes_ago, description="Does something"):
        repo = Repository.objects.create(
            full_name=f"example/{name}",
            owner="example",
            name=name,
            url=f"https://github.com/example/{name}",
            description=description,
        )
        Repository.objects.filter(pk=repo.pk).update(
            created_at=now - timedelta(minutes=minutes_ago)
        )
        AwesomeListItem.objects.create(awesome_list=awesome_list, repository=repo)
        return repo

    project("undescribed", big, 1, description="")
    newest_big = project("newest-big", big, 2)
    project("older-big", big, 3)
    project("from-hidden-list", hidden, 4)
    newest_small = project("newest-small", small, 60)

    response = client.get(reverse("landing"))

    assert response.context["recent_repositories"] == [newest_big, newest_small]
    cache.clear()


def test_landing_redirects_old_ranking_links_to_catalog_lenses(client):
    collection = AwesomeList.objects.create(
        name="CLI tools", slug="cli", source_url="https://github.com/example/cli"
    )
    url = reverse("landing")

    for params, expected in (
        ({"category": "cli"}, "/lists/cli/?view=trending"),
        ({"category": "cli", "ranking": "commits"}, "/lists/cli/?view=active"),
        ({"ranking": "commits"}, "/repos/?view=active"),
        ({"ranking": "growth"}, "/repos/?view=trending"),
    ):
        response = client.get(url, params)
        assert response.status_code == 301
        assert response["Location"] == expected

    collection.is_active = False
    collection.save()
    assert client.get(url, {"category": "cli"}).status_code == 404


def test_landing_explains_missing_history_and_links_to_catalog(client):
    cache.clear()
    response = client.get(reverse("landing"))
    assert response.status_code == 200
    assert b"No recorded gains" in response.content
    assert reverse("repos:search").encode() in response.content


def test_landing_page_preserves_legacy_root_search_queries(client):
    response = client.get(
        reverse("landing"),
        {
            "q": "django",
            "sort": "stars",
            "utm_source": "saved-search",
        },
    )

    assert response.status_code == 302
    assert (
        response["Location"]
        == f"{reverse('repos:search')}?q=django&sort=stars&utm_source=saved-search"
    )


def test_landing_page_keeps_tracking_only_queries_on_landing(client):
    response = client.get(reverse("landing"), {"utm_source": "newsletter"})

    assert response.status_code == 200


def test_landing_page_handles_authenticated_user_without_profile(
    auth_client,
    user,
    settings,
    monkeypatch,
):
    settings.POSTHOG_API_KEY = "phc_test"
    user.profile.delete()
    queued_tasks = []
    monkeypatch.setattr(
        "apps.pages.views.async_task",
        lambda *args, **kwargs: queued_tasks.append((args, kwargs)),
    )

    response = auth_client.get(reverse("landing"))

    assert response.status_code == 200
    assert queued_tasks == []


def test_landing_page_omits_active_sponsored_repository(client):
    cache.clear()
    HighlightedRepoPurchase.objects.create(
        stripe_checkout_session_id="cs_landing_highlight",
        status=HighlightedRepoPurchase.Status.ACTIVE,
        details_submitted_at=timezone.now(),
        repo_full_name="example/featured",
        repo_url="https://github.com/example/featured",
        short_description="A featured repository for the landing page.",
    )

    response = client.get(reverse("landing"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "example/featured" not in content
    assert_ad_free_layout(content)
    cache.clear()


def mark_password_reauthenticated(client, username):
    session = client.session
    session["account_authentication_methods"] = [
        {"method": "password", "at": time.time(), "username": username}
    ]
    session.save()


def test_login_page_is_github_only(client, settings):
    settings.SOCIALACCOUNT_PROVIDERS = {"github": {"APP": {"client_id": "x", "secret": "y"}}}

    response = client.get(reverse("account_login"))
    assert response.status_code == 200

    content = response.content.decode()
    assert "Continue with GitHub" in content
    assert "/accounts/github/login/" in content
    # Email/password and passkey login are gone.
    assert 'type="password"' not in content
    assert "Sign in with a passkey" not in content


def test_signup_page_is_github_only(client, settings):
    settings.SOCIALACCOUNT_PROVIDERS = {"github": {"APP": {"client_id": "x", "secret": "y"}}}

    response = client.get(reverse("account_signup"))
    assert response.status_code == 200

    content = response.content.decode()
    assert "Sign up with GitHub" in content
    assert "/accounts/github/login/" in content
    # Email/password and passkey signup are gone.
    assert 'type="password"' not in content
    assert "Sign up using a passkey" not in content


def test_email_signup_post_is_disabled(client, settings):
    settings.POSTHOG_API_KEY = ""

    response = client.post(
        reverse("account_signup"),
        data={
            "email": "newuser@example.com",
            "password1": "strong-test-pass-123",
        },
    )

    # GitHub is the only signup path: the POST is rejected and no account is made.
    assert response.status_code == 302
    assert response["Location"] == reverse("account_signup")
    assert not get_user_model().objects.filter(email="newuser@example.com").exists()


def test_dashboard_does_not_show_email_confirmation_reminder(client):
    user = get_user_model().objects.create_user(
        username="unverified",
        email="unverified@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": False},
    )
    client.force_login(user)

    response = client.get(reverse("home"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Your email is not yet confirmed" not in content
    assert "Welcome to Browse Awesome" in content


@pytest.mark.parametrize("page_name", ["landing", "repos:search", "guides:index", "account_login"])
def test_site_branding_and_default_social_card(client, page_name):
    response = client.get(reverse(page_name))
    assert response.status_code == 200
    content = response.content.decode()
    assert 'name="application-name" content="Browse Awesome"' in content
    assert 'property="og:site_name" content="Browse Awesome"' in content
    assert 'name="twitter:site" content="@browseawesome"' in content
    assert 'href="https://x.com/browseawesome"' in content
    assert "brand/favicon-32.png" in content
    assert "brand/apple-touch-icon.png" in content
    assert "brand/awesome-repos-social.png" in content


def test_favicon_fallback_redirects_to_static_icon(client):
    response = client.get("/favicon.ico")
    assert response.status_code == 302
    assert response.url == "/static/brand/favicon-32.png"


def test_landing_page_shows_github_button_for_anonymous_users(client, settings):
    settings.SOCIALACCOUNT_PROVIDERS = {"github": {"APP": {"client_id": "x", "secret": "y"}}}

    response = client.get(reverse("repos:search"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "brand/awesome-repos-mark.svg" in content
    assert "brand/apple-touch-icon.png" in content
    assert "brand/awesome-repos-social.png" in content
    assert "Search GitHub projects" in content
    assert "Browse awesome lists" in content
    # GitHub is the sole auth entry point; the old email-based buttons are gone.
    assert "/accounts/github/login/" in content
    assert "Start for Free" not in content


def test_landing_page_hides_github_button_for_authenticated_users(client):
    user = get_user_model().objects.create_user(
        username="loggedin",
        email="loggedin@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("repos:search"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Continue with GitHub" not in content


def test_public_nav_hides_personal_repository_links_for_anonymous_users(client):
    response = client.get(reverse("repos:search"))

    assert response.status_code == 200
    content = response.content.decode()
    assert f'href="{reverse("repos:starred")}"' not in content
    assert f'href="{reverse("repos:liked")}"' not in content
    assert 'href="/mcp-server"' not in content
    assert "MCP for AI agents" not in content


def test_settings_includes_copyable_mcp_setup_prompt(client, settings):
    settings.SITE_URL = "https://awesome.example"
    user = get_user_model().objects.create_user(
        username="mcp-settings-user",
        email="mcp-settings@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("settings"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "MCP for AI agents" in content
    assert "https://awesome.example/mcp" in content
    assert "Authentication: OAuth" in content
    assert "none required" not in content
    assert 'id="mcp-agent-setup-prompt"' in content
    assert 'data-copy-source="#mcp-agent-setup-prompt"' in content


def test_public_nav_shows_personal_repository_links_for_authenticated_users(client):
    user = get_user_model().objects.create_user(
        username="loggedin",
        email="loggedin@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("repos:search"))

    assert response.status_code == 200
    content = response.content.decode()
    assert f'href="{reverse("repos:starred")}"' in content
    assert f'href="{reverse("repos:liked")}"' in content


def test_public_pages_use_ad_free_layout(client):
    response = client.get(reverse("repos:search"))

    assert response.status_code == 200
    assert_ad_free_layout(response.content.decode())


def test_app_pages_use_ad_free_layout(client):
    user = get_user_model().objects.create_user(
        username="layoutuser",
        email="layoutuser@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("home"))

    assert response.status_code == 200
    assert_ad_free_layout(response.content.decode())


def test_settings_shows_email_confirmation_without_passkey_controls(client):
    user = get_user_model().objects.create_user(
        username="settingsuser",
        email="settingsuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": False},
    )
    client.force_login(user)

    response = client.get(reverse("settings"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Your email is not yet confirmed" in content
    assert "Add passkey" not in content
    assert reverse("mfa_add_webauthn") not in content
    assert "API key" not in content
    assert "Repository updates" in content
    assert "handleDeleteAccountTab($event)" in content


def test_settings_handles_users_without_allauth_email_address(client):
    user = get_user_model().objects.create_user(
        username="noemailaddress",
        email="noemailaddress@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("settings"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Your email is not yet confirmed" in content
    assert "Add passkey" not in content
    assert reverse("mfa_add_webauthn") not in content
    assert "Repository updates" in content


def test_settings_hides_email_confirmation_when_email_confirmed(client):
    user = get_user_model().objects.create_user(
        username="verifiedsettingsuser",
        email="verifiedsettingsuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    client.force_login(user)

    response = client.get(reverse("settings"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Your email is not yet confirmed" not in content
    assert "Confirmation needed" not in content
    assert "GitHub connection" in content
    assert "Add passkey" not in content
    assert reverse("mfa_add_webauthn") not in content
    assert "openDeleteAccount()" in content


def test_settings_hides_passkey_management_when_passkey_exists(client):
    user = get_user_model().objects.create_user(
        username="passkeyuser",
        email="passkeyuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    Authenticator.objects.create(
        user=user,
        type=Authenticator.Type.WEBAUTHN,
        data={"name": "Test passkey"},
    )
    client.force_login(user)

    response = client.get(reverse("settings"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Passkeys" not in content
    assert "Manage passkeys" not in content
    assert "Generate recovery codes" not in content
    assert reverse("mfa_list_webauthn") not in content
    assert reverse("mfa_generate_recovery_codes") not in content


def test_settings_hides_recovery_code_links(client):
    user = get_user_model().objects.create_user(
        username="recoverysettingsuser",
        email="recoverysettingsuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    Authenticator.objects.create(
        user=user,
        type=Authenticator.Type.WEBAUTHN,
        data={"name": "Test passkey"},
    )
    RecoveryCodes.activate(user)
    client.force_login(user)

    response = client.get(reverse("settings"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "View recovery codes" not in content
    assert reverse("mfa_view_recovery_codes") not in content


def test_mfa_index_uses_app_styling(client):
    user = get_user_model().objects.create_user(
        username="mfauser",
        email="mfauser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    client.force_login(user)

    response = client.get(reverse("mfa_index"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Passkeys" in content
    assert "Add passkey" in content
    assert "Recovery codes" in content
    assert "Menu:" not in content


def test_mfa_index_links_to_recovery_code_generation_when_passkey_exists(client):
    user = get_user_model().objects.create_user(
        username="mfarecoveryuser",
        email="mfarecoveryuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    Authenticator.objects.create(
        user=user,
        type=Authenticator.Type.WEBAUTHN,
        data={"name": "Test passkey"},
    )
    client.force_login(user)

    response = client.get(reverse("mfa_index"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Generate codes" in content
    assert reverse("mfa_generate_recovery_codes") in content


def test_recovery_codes_generate_page_uses_app_styling_and_creates_codes(client):
    user = get_user_model().objects.create_user(
        username="generatecodesuser",
        email="generatecodesuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    Authenticator.objects.create(
        user=user,
        type=Authenticator.Type.WEBAUTHN,
        data={"name": "Test passkey"},
    )
    assert client.login(username="generatecodesuser", password="strong-test-pass-123")
    mark_password_reauthenticated(client, "generatecodesuser")

    response = client.get(reverse("mfa_generate_recovery_codes"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Generate recovery codes" in content
    assert "Recovery codes are the fallback for passkey-protected accounts." in content
    assert "Menu:" not in content

    response = client.post(reverse("mfa_generate_recovery_codes"))

    assert response.status_code == 302
    assert response["Location"] == reverse("mfa_view_recovery_codes")
    assert Authenticator.objects.filter(
        user=user,
        type=Authenticator.Type.RECOVERY_CODES,
    ).exists()


def test_recovery_codes_page_uses_app_styling(client):
    user = get_user_model().objects.create_user(
        username="viewcodesuser",
        email="viewcodesuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    RecoveryCodes.activate(user)
    assert client.login(username="viewcodesuser", password="strong-test-pass-123")
    mark_password_reauthenticated(client, "viewcodesuser")

    response = client.get(reverse("mfa_view_recovery_codes"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Recovery codes" in content
    assert "Download codes" in content
    assert "Generate new codes" in content
    assert reverse("mfa_download_recovery_codes") in content
    assert reverse("mfa_generate_recovery_codes") in content
    assert "Menu:" not in content


def test_recovery_codes_page_can_require_save_confirmation(client, settings):
    settings.MFA_RECOVERY_CODES_SHOW_ONCE = True
    user = get_user_model().objects.create_user(
        username="viewoncecodesuser",
        email="viewoncecodesuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    RecoveryCodes.activate(user)
    assert client.login(username="viewoncecodesuser", password="strong-test-pass-123")
    mark_password_reauthenticated(client, "viewoncecodesuser")

    response = client.get(reverse("mfa_view_recovery_codes"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "I have saved my recovery codes" in content
    assert "allauth.recoveryCodes.forms.viewForm" in content
    assert "Download codes" not in content


def test_webauthn_add_page_loads_styled_form_and_scripts(client):
    user = get_user_model().objects.create_user(
        username="addpasskeyuser",
        email="addpasskeyuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": True},
    )
    assert client.login(username="addpasskeyuser", password="strong-test-pass-123")
    mark_password_reauthenticated(client, "addpasskeyuser")

    response = client.get(reverse("mfa_add_webauthn"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Add passkey" in content
    assert 'id="mfa_webauthn_add"' in content
    assert "allauth.webauthn.forms.addForm" in content
    assert "mfa/js/webauthn.js" in content
    assert "Menu:" not in content


def test_reauthenticate_page_uses_app_styling(client):
    user = get_user_model().objects.create_user(
        username="reauthuser",
        email="reauthuser@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("account_reauthenticate"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Confirm access" in content
    assert "Menu:" not in content


def test_account_email_page_uses_app_styling(client):
    user = get_user_model().objects.create_user(
        username="emailpageuser",
        email="emailpageuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": False},
    )
    client.force_login(user)

    response = client.get(reverse("account_email"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Email addresses" in content
    assert "Re-send verification" in content
    assert "Menu:" not in content


def test_social_connections_page_uses_app_styling(client, settings):
    settings.SOCIALACCOUNT_PROVIDERS = {"github": {"APP": {"client_id": "x", "secret": "y"}}}
    user = get_user_model().objects.create_user(
        username="githubconnectionsuser",
        email="githubconnectionsuser@example.com",
        password="strong-test-pass-123",
    )
    SocialAccount.objects.create(
        user=user,
        provider="github",
        uid="12345",
        extra_data={"login": "octocat"},
    )
    client.force_login(user)

    response = client.get(reverse("socialaccount_connections"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "Connected accounts" in content
    assert "octocat" in content
    assert "Remove selected account" in content
    assert "Remove this connected account?" in content
    assert "Connect GitHub" not in content
    assert "data-social-account-connections" in content
    assert "Menu:" not in content


def test_social_connections_page_shows_connect_cta_without_connected_account(client, settings):
    settings.SOCIALACCOUNT_PROVIDERS = {"github": {"APP": {"client_id": "x", "secret": "y"}}}
    user = get_user_model().objects.create_user(
        username="nogithubconnectionsuser",
        email="nogithubconnectionsuser@example.com",
        password="strong-test-pass-123",
    )
    client.force_login(user)

    response = client.get(reverse("socialaccount_connections"))

    assert response.status_code == 200
    content = response.content.decode()
    assert "No third-party accounts are connected yet." in content
    assert "Connect GitHub" in content
    assert "Remove selected account" not in content


def test_settings_resend_confirmation_uses_email_code(client, monkeypatch):
    sent_confirmations = []

    def fake_send_confirmation_mail(self, request, emailconfirmation, signup):
        sent_confirmations.append((emailconfirmation, signup))

    monkeypatch.setattr(
        "awesome_repos.adapters.CustomAccountAdapter.send_confirmation_mail",
        fake_send_confirmation_mail,
    )
    user = get_user_model().objects.create_user(
        username="resenduser",
        email="resenduser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": False},
    )
    client.force_login(user)

    response = client.post(reverse("resend_confirmation"))

    assert response.status_code == 302
    assert response["Location"] == reverse("account_email_verification_sent")
    assert len(list(get_messages(response.wsgi_request))) == 1
    assert len(sent_confirmations) == 1
    emailconfirmation, signup = sent_confirmations[0]
    assert signup is False
    assert emailconfirmation.key == client.session["account_email_verification_code"]["code"]
    assert not EmailAddress.objects.get(user=user, email=user.email).verified


def test_settings_resend_confirmation_requires_post(client):
    user = get_user_model().objects.create_user(
        username="resendgetuser",
        email="resendgetuser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": False},
    )
    client.force_login(user)

    response = client.get(reverse("resend_confirmation"))

    assert response.status_code == 405


def test_settings_resend_confirmation_code_confirms_email(client, monkeypatch):
    sent_confirmations = []

    def fake_send_confirmation_mail(self, request, emailconfirmation, signup):
        sent_confirmations.append(emailconfirmation)

    monkeypatch.setattr(
        "awesome_repos.adapters.CustomAccountAdapter.send_confirmation_mail",
        fake_send_confirmation_mail,
    )
    user = get_user_model().objects.create_user(
        username="confirmresenduser",
        email="confirmresenduser@example.com",
        password="strong-test-pass-123",
    )
    EmailAddress.objects.update_or_create(
        user=user,
        email=user.email,
        defaults={"primary": True, "verified": False},
    )
    client.force_login(user)

    response = client.post(reverse("resend_confirmation"))

    assert response.status_code == 302
    assert len(sent_confirmations) == 1
    confirm_response = client.post(
        reverse("account_email_verification_sent"),
        data={"code": sent_confirmations[0].key},
    )

    assert confirm_response.status_code == 302
    assert EmailAddress.objects.get(user=user, email=user.email).verified is True


def test_mailgun_sender_defaults_are_configurable():
    assert settings.DEFAULT_FROM_EMAIL == "LVTD LLC from Browse Awesome <rasul@lvtd.dev>"
    assert settings.SERVER_EMAIL == "Browse Awesome Errors <rasul@lvtd.dev>"
    assert settings.ANYMAIL["MAILGUN_SENDER_DOMAIN"] == "awesome.lvtd.dev"
