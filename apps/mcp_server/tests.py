from datetime import timedelta

import pytest
from django.utils import timezone
from starlette.testclient import TestClient

from apps.mcp_server import monitoring
from apps.mcp_server.models import McpOAuthAccessToken, McpOAuthClient
from apps.mcp_server.monitoring import MCPToolUserError, record_mcp_tool_call
from apps.repos.models import AwesomeList, AwesomeListItem, Repository


@pytest.fixture
def asgi_client():
    from awesome_repos.asgi import application

    with TestClient(application) as client:
        yield client


def _mcp_headers(token: str = "") -> dict:
    headers = {
        "accept": "application/json, text/event-stream",
        "mcp-protocol-version": "2025-11-25",
    }
    if token:
        headers["authorization"] = f"Bearer {token}"
    return headers


@pytest.fixture
def access_token(django_user_model):
    user = django_user_model.objects.create_user(
        username="mcpuser", email="mcpuser@example.com", password="password123"
    )
    oauth_client = McpOAuthClient.objects.create(
        client_name="pytest", redirect_uris=["http://127.0.0.1:1/callback"]
    )
    return McpOAuthAccessToken.objects.create(
        client=oauth_client,
        user=user,
        resource="https://testserver/mcp",
        expires_at=timezone.now() + timedelta(hours=1),
    ).token


def test_mcp_tool_user_errors_are_not_tracked_as_server_failures(monkeypatch):
    queued_events = []
    exception_logs = []

    monkeypatch.setattr(
        monitoring,
        "queue_track_event",
        lambda **kwargs: queued_events.append(kwargs),
    )
    monkeypatch.setattr(
        monitoring.logger,
        "exception",
        lambda *args, **kwargs: exception_logs.append((args, kwargs)),
    )

    with pytest.raises(MCPToolUserError, match="No matching record"):
        record_mcp_tool_call(
            "get_repository",
            lambda: (_ for _ in ()).throw(MCPToolUserError("No matching record was found.")),
        )

    assert exception_logs == []
    assert queued_events[0]["event_name"] == "mcp_tool_called"
    assert queued_events[0]["properties"]["success"] is True
    assert queued_events[0]["properties"]["tool_error"] is True
    assert queued_events[0]["properties"]["error_type"] == "MCPToolUserError"


@pytest.mark.django_db(transaction=True)
def test_mcp_initialize_and_tools_list(asgi_client, access_token):
    initialize_response = asgi_client.post(
        "/mcp",
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-11-25",
                "capabilities": {},
                "clientInfo": {"name": "pytest", "version": "1.0.0"},
            },
        },
        headers=_mcp_headers(access_token),
    )

    assert initialize_response.status_code == 200
    initialize_payload = initialize_response.json()
    assert initialize_payload["result"]["protocolVersion"] == "2025-11-25"
    assert "tools" in initialize_payload["result"]["capabilities"]
    assert initialize_payload["result"]["serverInfo"]["name"] == "awesome-repos"

    tools_response = asgi_client.post(
        "/mcp",
        json={"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        headers=_mcp_headers(access_token),
    )

    assert tools_response.status_code == 200
    tools = tools_response.json()["result"]["tools"]
    tool_names = {tool["name"] for tool in tools}
    assert {
        "search_repositories",
        "get_repository",
        "search_awesome_lists",
        "get_awesome_list",
        "search_awesome_list_repositories",
    } <= tool_names
    search_tool = next(tool for tool in tools if tool["name"] == "search_repositories")
    assert search_tool["annotations"]["readOnlyHint"] is True


@pytest.mark.django_db(transaction=True)
def test_mcp_search_repositories_tool_uses_shared_search_service(asgi_client, access_token):
    awesome_list = AwesomeList.objects.create(
        name="Awesome Django",
        slug="awesome-django",
        source_url="https://github.com/wsvincent/awesome-django",
        repo_full_name="wsvincent/awesome-django",
    )
    django_repo = Repository.objects.create(
        full_name="django/django",
        owner="django",
        name="django",
        url="https://github.com/django/django",
        description="Python web framework",
        language="Python",
        stars=90000,
        topics=["django", "web"],
        detected_stacks=["django"],
        uses_ai_for_development=True,
        ai_development_signals=[
            {
                "path": "AGENTS.md",
                "kind": "file",
                "tool": "Agent instructions",
                "signal": "agent_instructions",
            }
        ],
    )
    Repository.objects.create(
        full_name="expressjs/express",
        owner="expressjs",
        name="express",
        url="https://github.com/expressjs/express",
        description="Node web framework",
        language="JavaScript",
        stars=65000,
        topics=["node", "web"],
    )
    AwesomeListItem.objects.create(awesome_list=awesome_list, repository=django_repo)

    response = asgi_client.post(
        "/mcp",
        json={
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "search_repositories",
                "arguments": {
                    "q": "framework",
                    "language": "Python",
                    "topic": "django",
                    "framework": "django",
                    "has_file": ["AGENTS.md"],
                    "sort": "star_growth",
                },
            },
        },
        headers=_mcp_headers(access_token),
    )

    assert response.status_code == 200
    result = response.json()["result"]
    assert result["isError"] is False
    assert result["structuredContent"]["pagination"]["count"] == 1
    assert result["structuredContent"]["results"][0]["full_name"] == "django/django"
    assert "django/django" in result["content"][0]["text"]


@pytest.mark.django_db(transaction=True)
def test_mcp_requires_an_oauth_access_token(asgi_client, access_token):
    request = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}

    anonymous = asgi_client.post("/mcp", json=request, headers=_mcp_headers())
    assert anonymous.status_code == 401
    challenge = anonymous.headers["www-authenticate"]
    assert challenge.startswith("Bearer ")
    assert "/.well-known/oauth-protected-resource/mcp" in challenge
    assert "invalid_token" not in challenge

    wrong = asgi_client.post("/mcp", json=request, headers=_mcp_headers("not-a-real-token"))
    assert wrong.status_code == 401
    assert 'error="invalid_token"' in wrong.headers["www-authenticate"]

    assert asgi_client.get("/mcp", headers={"accept": "text/event-stream"}).status_code == 401

    allowed = asgi_client.post("/mcp", json=request, headers=_mcp_headers(access_token))
    assert allowed.status_code == 200

    McpOAuthAccessToken.objects.update(revoked_at=timezone.now())
    revoked = asgi_client.post("/mcp", json=request, headers=_mcp_headers(access_token))
    assert revoked.status_code == 401


@pytest.mark.django_db(transaction=True)
def test_mcp_handles_get_and_notifications_for_signed_in_clients(asgi_client, access_token):
    get_response = asgi_client.get(
        "/mcp",
        headers={"accept": "text/event-stream", "authorization": f"Bearer {access_token}"},
    )

    assert get_response.status_code == 405

    notification_response = asgi_client.post(
        "/mcp",
        json={"jsonrpc": "2.0", "method": "notifications/initialized"},
        headers=_mcp_headers(access_token),
    )

    assert notification_response.status_code == 202
    assert notification_response.content == b""
