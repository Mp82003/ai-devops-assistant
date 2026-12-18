
import asyncio
from mcp import Client

from app.mcp_server.server import mcp


async def get_available_tools():
    """Discover tools exposed by the MCP server."""

    async with Client(mcp) as client:
        result = await client.list_tools()

        return [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.input_schema,
            }
            for tool in result.tools
        ]


async def execute_tool(tool_name, arguments=None):
    """Execute an MCP tool by name."""

    async with Client(mcp) as client:
        result = await client.call_tool(
            tool_name,
            arguments or {}
        )

        return {
            "is_error": result.is_error,
            "content": [
                item.text
                for item in result.content
                if hasattr(item, "text")
            ],
            "structured_content": result.structured_content,
        }


def list_tools():
    """Synchronous wrapper for tool discovery."""
    return asyncio.run(get_available_tools())


def run_tool(tool_name, arguments=None):
    """Synchronous wrapper for MCP tool execution."""
    return asyncio.run(execute_tool(tool_name, arguments))
