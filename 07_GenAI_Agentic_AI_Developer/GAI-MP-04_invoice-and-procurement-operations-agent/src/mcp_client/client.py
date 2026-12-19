import asyncio,sys
from contextlib import AsyncExitStack
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from src.config import MCP_TIMEOUT_SECONDS
class ProcurementMCPClient:
 def __init__(self):self.stack=AsyncExitStack();self.session=None
 async def connect(self):
  params=StdioServerParameters(command=sys.executable,args=["-m","src.mcp_server.server"])
  read,write=await self.stack.enter_async_context(stdio_client(params))
  self.session=await self.stack.enter_async_context(ClientSession(read,write))
  await asyncio.wait_for(self.session.initialize(),timeout=MCP_TIMEOUT_SECONDS)
  return await asyncio.wait_for(self.session.list_tools(),timeout=MCP_TIMEOUT_SECONDS)
 async def call(self,name,arguments):
  if self.session is None:raise RuntimeError("MCP client is not connected")
  available={x.name for x in (await self.session.list_tools()).tools}
  if name not in available:raise ValueError("Unknown MCP tool")
  return await asyncio.wait_for(self.session.call_tool(name,arguments),timeout=MCP_TIMEOUT_SECONDS)
 async def close(self):await self.stack.aclose()
async def discover_tools():
 client=ProcurementMCPClient()
 try:
  result=await client.connect()
  return [{"name":x.name,"description":x.description,"input_schema":x.inputSchema} for x in result.tools]
 finally:await client.close()
async def call_tool(name,arguments):
 client=ProcurementMCPClient()
 try:await client.connect();return await client.call(name,arguments)
 finally:await client.close()
def call_tool_sync(name,arguments):return asyncio.run(call_tool(name,arguments))
if __name__=="__main__":print(asyncio.run(discover_tools()))
