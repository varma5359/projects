import pytest
from src.mcp_client.client import discover_tools,call_tool
@pytest.mark.integration
def test_mcp_discovers_and_calls_read_only_supplier_tool():
 tools=__import__("asyncio").run(discover_tools())
 names={item["name"] for item in tools}
 assert {"lookup_supplier_mcp","fetch_purchase_order_mcp","fetch_goods_receipt_mcp","calculate_invoice_variance_mcp"}<=names
 result=__import__("asyncio").run(call_tool("lookup_supplier_mcp",{"supplier_id":"SUP-100"}))
 assert not getattr(result,"isError",False)
 import json\n data=result.structuredContent or json.loads(result.content[0].text)\n assert data["supplier_id"]=="SUP-100"
@pytest.mark.integration
def test_mcp_rejects_unknown_tool():
 with pytest.raises(ValueError):
  __import__("asyncio").run(call_tool("create_payable","{}"))
