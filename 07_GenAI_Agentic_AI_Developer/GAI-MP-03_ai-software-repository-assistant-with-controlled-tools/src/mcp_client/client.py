import asyncio
import sys
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

class RepositoryMCPClient:
    def __init__(self):
        self.stack = AsyncExitStack()
        self.session = None

    async def connect(self):
        params = StdioServerParameters(command=sys.executable, args=["-m", "src.mcp_server.server"])
        read, write = await self.stack.enter_async_context(stdio_client(params))
        self.session = await self.stack.enter_async_context(ClientSession(read, write))
        await self.session.initialize()
        return await self.session.list_tools()

    async def call(self, name: str, arguments: dict):
        if self.session is None:
            raise RuntimeError("MCP client is not connected")
        tools = await self.session.list_tools()
        allowed = {item.name for item in tools.tools}
        if name not in allowed:
            raise ValueError("Unknown MCP tool")
        return await asyncio.wait_for(self.session.call_tool(name, arguments), timeout=20)

    async def close(self):
        await self.stack.aclose()

async def discover_tools():
    client = RepositoryMCPClient()
    try:
        response = await client.connect()
        return [{"name": item.name, "description": item.description, "input_schema": item.inputSchema} for item in response.tools]
    finally:
        await client.close()

if __name__ == "__main__":
    print(asyncio.run(discover_tools()))

async def call_tool(name: str, arguments: dict):
    client = RepositoryMCPClient()
    try:
        await client.connect()
        return await client.call(name, arguments)
    finally:
        await client.close()

def call_tool_sync(name: str, arguments: dict):
    return asyncio.run(call_tool(name, arguments))
