"""MCP client that discovers a server capability before invoking it."""
import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def search_with_mcp(query: str):
    server = StdioServerParameters(command=sys.executable, args=["-m", "knowledge_assistant.mcp_server"])
    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            available = await session.list_tools()
            if "search_documents" not in {tool.name for tool in available.tools}:
                raise RuntimeError("MCP server does not expose search_documents")
            result = await session.call_tool("search_documents", {"query": query, "top_k": 5})
            return result.content

if __name__ == "__main__":
    print(asyncio.run(search_with_mcp("pump restart safety")))
