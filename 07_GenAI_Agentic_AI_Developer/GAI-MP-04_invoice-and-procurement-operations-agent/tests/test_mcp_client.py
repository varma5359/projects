import asyncio
import json
import pytest
from src.mcp_client.client import discover_tools, call_tool


@pytest.mark.integration
def test_mcp_discovers_and_calls_role_scoped_procurement_tools():
    tools = asyncio.run(discover_tools())
    names = {item["name"] for item in tools}
    assert {
        "lookup_supplier_mcp",
        "fetch_purchase_order_mcp",
        "fetch_goods_receipt_mcp",
        "calculate_invoice_variance_mcp",
        "create_exception_case",
        "create_extraction_exception_case",
    } <= names
    result = asyncio.run(call_tool(
        "lookup_supplier_mcp",
        {"supplier_id": "SUP-100", "actor_role": "ap"},
    ))
    assert not getattr(result, "isError", False)
    data = result.structuredContent or json.loads(result.content[0].text)
    assert data["supplier_id"] == "SUP-100"


@pytest.mark.integration
def test_mcp_rejects_unknown_tool():
    with pytest.raises(ValueError):
        asyncio.run(call_tool("create_payable", {}))


@pytest.mark.integration
def test_mcp_enforces_role_on_exception_case_creation():
    result = asyncio.run(call_tool(
        "create_exception_case",
        {"invoice": {}, "match": {}, "actor_role": "reviewer"},
    ))
    assert getattr(result, "isError", False)


@pytest.mark.integration
def test_mcp_rejects_unknown_role_for_read_tool():
    result = asyncio.run(call_tool(
        "lookup_supplier_mcp",
        {"supplier_id": "SUP-100", "actor_role": "guest"},
    ))
    assert getattr(result, "isError", False)
