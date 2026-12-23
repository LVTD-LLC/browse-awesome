"""OAuth protection for the hosted MCP transport.

Only access tokens issued by this site's OAuth endpoints are accepted, so every
MCP request belongs to a registered Browse Awesome account.
"""

from urllib.parse import urlsplit, urlunsplit

from asgiref.sync import sync_to_async
from django.conf import settings
from django.db import close_old_connections
from django.utils import timezone
from starlette.datastructures import Headers
from starlette.responses import JSONResponse

from apps.mcp_server.models import McpOAuthAccessToken

MCP_OAUTH_SCOPE = "mcp:user"
LOCAL_HOSTNAMES = {"localhost", "127.0.0.1", "0.0.0.0", "::1"}


def build_absolute_public_url(path: str) -> str:
    """Build a public URL from SITE_URL and upgrade non-local HTTP origins to HTTPS."""
    base_url = settings.SITE_URL.rstrip("/")
    parsed = urlsplit(base_url)
    hostname = parsed.hostname or ""
    is_local = hostname in LOCAL_HOSTNAMES or hostname.endswith(".localhost")
    if parsed.scheme == "http" and not is_local:
        base_url = urlunsplit(parsed._replace(scheme="https")).rstrip("/")
    return f"{base_url}/{path.lstrip('/')}"


def canonical_mcp_resource_url() -> str:
    return build_absolute_public_url("/mcp").rstrip("/")


def protected_resource_metadata_url() -> str:
    return build_absolute_public_url("/.well-known/oauth-protected-resource/mcp")


def build_www_authenticate_header(error: str | None = None) -> str:
    parts = [
        f'resource_metadata="{protected_resource_metadata_url()}"',
        f'scope="{MCP_OAUTH_SCOPE}"',
    ]
    if error:
        parts.insert(0, f'error="{error}"')
    return "Bearer " + ", ".join(parts)


def _bearer_token(headers) -> str:
    authorization = headers.get("authorization", "")
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() == "bearer" and token.strip():
        return token.strip()
    return ""


def authenticate_mcp_headers(headers):
    """Return the active user for a valid OAuth access token, else None."""
    token = _bearer_token(headers)
    if not token:
        return None

    close_old_connections()
    try:
        access_token = (
            McpOAuthAccessToken.objects.select_related("user")
            .filter(
                token=token,
                revoked_at__isnull=True,
                expires_at__gt=timezone.now(),
                user__is_active=True,
            )
            .first()
        )
        return access_token.user if access_token is not None else None
    finally:
        close_old_connections()


class McpAuthMiddleware:
    """Reject MCP requests that do not carry a valid OAuth access token."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope.get("method") == "OPTIONS":
            await self.app(scope, receive, send)
            return

        headers = Headers(scope=scope)
        user = await sync_to_async(authenticate_mcp_headers, thread_sensitive=True)(headers)
        if user is not None:
            await self.app({**scope, "mcp_user_id": user.pk}, receive, send)
            return

        response = JSONResponse(
            {"detail": "Sign in with a Browse Awesome account to use this MCP server."},
            status_code=401,
            headers={
                "WWW-Authenticate": build_www_authenticate_header(
                    "invalid_token" if _bearer_token(headers) else None
                )
            },
        )
        await response(scope, receive, send)
