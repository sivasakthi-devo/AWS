import os
import logging
from mcp.client.streamable_http import streamablehttp_client
from strands.tools.mcp.mcp_client import MCPClient

logger = logging.getLogger(__name__)

def get_gateway_mcp_client(auth_header: str) -> MCPClient | None:
    url = os.environ.get("AGENTCORE_GATEWAY_MY_GATEWAY_SECURE_URL")

    if not url:
        logger.warning("Gateway URL not set")
        return None

    return MCPClient(lambda: streamablehttp_client(
        url=url.rstrip("/") + "/mcp",
        headers={"Authorization": auth_header}
    ))
