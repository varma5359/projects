import asyncio, json, sys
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
            result=await asyncio.wait_for(session.call_tool(name,arguments),timeout=15)
            if not result.content:
                return {}
            return json.loads(result.content[0].text)

def call_tool(name: str, arguments: dict):
    return asyncio.run(call_research_tool(name,arguments))
