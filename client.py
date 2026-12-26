
import asyncio

from mcp import Client, StdioServerParameters


# Configure how the client launches the MCP server
server = StdioServerParameters(
    command="uv",
    args=["run", "server.py"]
)


async def main():

    # Connect to the MCP server
    async with Client(server) as client:

        print("Connected to MyData MCP Server!")

        # Discover available tools
        tools = await client.list_tools()

        print("\nAvailable MCP Tools:")

        for tool in tools.tools:
            print("-", tool.name)

        # Call the list_projects tool
        result = await client.call_tool("list_projects", {})

        print("\nProject Information:")
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
