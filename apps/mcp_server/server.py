from django.conf import settings
from fastmcp import FastMCP

from apps.mcp_server.auth import McpAuthMiddleware
from apps.mcp_server.monitoring import MCPMonitoringMiddleware
from apps.mcp_server.tools import register_tools

MCP_MOUNT_PATH = "/mcp"
MCP_INTERNAL_PATH = "/"


def build_mcp_server() -> FastMCP:
    server = FastMCP(
        name="awesome-repos",
        instructions=(
            "Use these read-only tools to search Browse Awesome data. "
            "Requests are authorized with OAuth: sign in with a Browse Awesome account "
            "when your MCP client opens the browser."
        ),
        version="0.1.0",
        website_url=settings.SITE_URL,
    )
    register_tools(server)
    return server


mcp_server = build_mcp_server()
_mcp_http_app = mcp_server.http_app(
    path=MCP_INTERNAL_PATH,
    transport="streamable-http",
    json_response=True,
    stateless_http=True,
)
# Monitoring wraps auth so rejected requests are still counted.
mcp_asgi_app = MCPMonitoringMiddleware(McpAuthMiddleware(_mcp_http_app))
