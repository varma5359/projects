import asyncio, json, sys, time
from src.observability import log_event
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def call_research_tool(name: str, arguments: dict):
    params=StdioServerParameters(command=sys.executable,args=["-m","src.mcp_server"])
    async with stdio_client(params) as (read_stream,write_stream):
        async with ClientSession(read_stream,write_stream) as session:
            await session.initialize()
            available=await session.list_tools()
            if name not in {tool.name for tool in available.tools}:
                raise RuntimeError(f"MCP server does not expose {name}")
            started=time.perf_counter()
            result=await asyncio.wait_for(session.call_tool(name,arguments),timeout=15)
            log_event("mcp_tool_call",tool=name,success=not result.isError,
                latency_ms=round((time.perf_counter()-started)*1000,2))
            if not result.content:
                return {}
            value=result.content[0].text
            for _ in range(3):
                if not isinstance(value,str):
                    break
                try:
                    value=json.loads(value)
                except json.JSONDecodeError:
                    break
            return value

def call_tool(name: str, arguments: dict):
    return asyncio.run(call_research_tool(name,arguments))
