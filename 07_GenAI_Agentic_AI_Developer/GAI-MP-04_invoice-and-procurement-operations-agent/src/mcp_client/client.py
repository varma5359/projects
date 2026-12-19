import asyncio
import json
import os
import sys
import time
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from src.config import MCP_TIMEOUT_SECONDS
from src.observability.audit import record_event


class ProcurementMCPClient:
    def __init__(self):
        self.stack = AsyncExitStack()
        self.session = None

    async def connect(self):
        params = StdioServerParameters(
            command=sys.executable,
            args=["-m", "src.mcp_server.server"],
            env=os.environ.copy(),
        )
        read_stream, write_stream = await self.stack.enter_async_context(stdio_client(params))
        self.session = await self.stack.enter_async_context(ClientSession(read_stream, write_stream))
        await asyncio.wait_for(self.session.initialize(), timeout=MCP_TIMEOUT_SECONDS)
        return await asyncio.wait_for(self.session.list_tools(), timeout=MCP_TIMEOUT_SECONDS)

    async def call(self, name, arguments):
        if self.session is None:
            raise RuntimeError("MCP client is not connected")
        available = await asyncio.wait_for(self.session.list_tools(), timeout=MCP_TIMEOUT_SECONDS)
        names = {item.name for item in available.tools}
        if name not in names:
            raise ValueError(f"Unknown MCP tool: {name}")
        started = time.perf_counter()
        result = await asyncio.wait_for(
            self.session.call_tool(name, arguments),
            timeout=MCP_TIMEOUT_SECONDS,
        )
        record_event("mcp_tool_completed", details={
            "tool": name,
            "success": not getattr(result, "isError", False),
            "latency_ms": round((time.perf_counter() - started) * 1000, 2),
        })
        return result

    async def close(self):
        await self.stack.aclose()


async def discover_tools():
    client = ProcurementMCPClient()
    try:
        result = await client.connect()
        return [
            {"name": item.name, "description": item.description, "input_schema": item.inputSchema}
            for item in result.tools
        ]
    finally:
        await client.close()


async def call_tool(name, arguments):
    client = ProcurementMCPClient()
    started = time.perf_counter()
    try:
        await client.connect()
        return await client.call(name, arguments)
    except Exception as exc:
        record_event("mcp_tool_failed", details={
            "tool": name,
            "error_type": type(exc).__name__,
            "latency_ms": round((time.perf_counter() - started) * 1000, 2),
        })
        raise
    finally:
        await client.close()


def call_tool_sync(name, arguments):
    return asyncio.run(call_tool(name, arguments))


if __name__ == "__main__":
    print(json.dumps(asyncio.run(discover_tools()), indent=2))
