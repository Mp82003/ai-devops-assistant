
import asyncio
from mcp import Client

from app.mcp_server.server import mcp


async def main():
    async with Client(mcp) as client:

        # Discover available MCP tools
        result = await client.list_tools()

        print("\nRegistered MCP Tools:")

        for tool in result.tools:
            print(f"- {tool.name}")

        print(f"\nTotal tools discovered: {len(result.tools)}")

        # Call one tool through the MCP client
        print("\nTesting CPU monitoring tool:")

        response = await client.call_tool("cpu_usage", {})

        print(response)


if __name__ == "__main__":
    asyncio.run(main())
