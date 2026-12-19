import asyncio
import pytest
from src.mcp_client.client import RepositoryMCPClient

@pytest.mark.integration
def test_mcp_server_discovers_read_only_tools():
    async def run():
        client=RepositoryMCPClient()
        try:
            response=await client.connect()
            names={tool.name for tool in response.tools}
            assert {"mcp_index_repository","mcp_list_files","mcp_search_code","mcp_semantic_search","mcp_read_file","mcp_inspect_dependencies","mcp_discover_tests"} <= names
            result=await client.call("mcp_list_files",{"path_glob":"*.md"})
            assert not getattr(result,"isError",False)
        finally:
            await client.close()
    asyncio.run(run())
