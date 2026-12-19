from src.mcp_client import call_tool

def test_mcp_client_discovers_and_calls_approved_source_tools():
    policy={
        "allowed_domains":[],
        "excluded_domains":["excluded.example.net"],
        "date_from":"2026-01-01",
        "date_to":"2026-12-31"
    }
    results=call_tool("search_sources",{
        "query":"renewable generation capacity",**policy,"max_sources":5
    })
    assert any(item["source_id"]=="NS-001" for item in results)

    blocked=call_tool("open_source",{
        "source_id":"NS-004",**policy
    })
    assert "error" in blocked
