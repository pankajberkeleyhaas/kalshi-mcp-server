"""
Market Discovery Tools for Kalshi MCP Server.
"""
import json
import logging
from typing import Dict, Any, List, Optional
import httpx
import mcp.types as types

logger = logging.getLogger(__name__)

# Kalshi API base URL (Production)
KALSHI_API_URL = "https://trading-api.kalshi.com/trade-api/v2"

async def list_markets(
    limit: int = 20,
    cursor: Optional[str] = None,
    series_ticker: Optional[str] = None,
    ticker: Optional[str] = None
) -> Dict[str, Any]:
    """
    List markets from Kalshi API.
    """
    try:
        params = {"limit": limit}
        if cursor: params["cursor"] = cursor
        if series_ticker: params["series_ticker"] = series_ticker
        if ticker: params["ticker"] = ticker

        async with httpx.AsyncClient(timeout=30.0) as client:
            url = f"{KALSHI_API_URL}/markets"
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
    except Exception as e:
        logger.error(f"Failed to list Kalshi markets: {e}")
        raise

def get_tools() -> List[types.Tool]:
    return [
        types.Tool(
            name="list_kalshi_markets",
            description="List and filter Kalshi markets.",
            inputSchema={
                "type": "object",
                "properties": {
                    "limit": {"type": "integer", "default": 20},
                    "series_ticker": {"type": "string", "description": "Filter by series ticker (e.g., 'FED')"},
                    "ticker": {"type": "string", "description": "Filter by specific market ticker"}
                }
            }
        )
    ]

async def handle_tool(name: str, arguments: Dict[str, Any]) -> List[types.TextContent]:
    if name == "list_kalshi_markets":
        result = await list_markets(**arguments)
        return [types.TextContent(type="text", text=json.dumps(result, indent=2))]
    raise ValueError(f"Unknown tool: {name}")
