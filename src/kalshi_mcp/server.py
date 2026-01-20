"""
Main entry point for Kalshi MCP Server.
"""
import asyncio
import logging
from mcp.server import Server
import mcp.types as types
from mcp.server.stdio import stdio_server

from .tools import market_discovery

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kalshi-mcp-server")

# Initialize MCP server
server = Server("kalshi-mcp-server")

@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """List available Kalshi tools."""
    tools = []
    tools.extend(market_discovery.get_tools())
    return tools

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle Kalshi tool calls."""
    try:
        # Route to market discovery tools
        if name.startswith("list_kalshi"):
            return await market_discovery.handle_tool(name, arguments)
        
        raise ValueError(f"Unknown tool: {name}")
    except Exception as e:
        logger.error(f"Error calling tool {name}: {e}")
        return [types.TextContent(type="text", text=f"Error: {str(e)}")]

async def main():
    """Run the Kalshi MCP server."""
    logger.info("Starting Kalshi MCP server...")
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())
