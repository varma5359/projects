from mcp.server.fastmcp import FastMCP
from src.services.repository import lookup_supplier,fetch_purchase_order,fetch_goods_receipt
from src.services.reconciliation import reconcile
from src.models import InvoiceExtraction,PurchaseOrder,GoodsReceipt
server=FastMCP("cedarline-procurement-tools")
@server.tool()
def lookup_supplier_mcp(supplier_id:str)->dict:
 """Read-only supplier lookup."""
 return lookup_supplier(supplier_id)
@server.tool()
def fetch_purchase_order_mcp(po_number:str,supplier_id:str)->dict:
 """Read-only PO lookup."""
 return fetch_purchase_order(po_number,supplier_id).model_dump(mode="json")
@server.tool()
def fetch_goods_receipt_mcp(po_number:str,supplier_id:str)->dict:
 """Read-only goods receipt lookup."""
 return fetch_goods_receipt(po_number,supplier_id).model_dump(mode="json")
@server.tool()
def calculate_invoice_variance_mcp(invoice:dict,purchase_order:dict,goods_receipt:dict)->list[dict]:
 """Deterministic reconciliation; never approves or posts a payable."""
 return [v.model_dump(mode="json") for v in reconcile(InvoiceExtraction.model_validate(invoice),PurchaseOrder.model_validate(purchase_order),GoodsReceipt.model_validate(goods_receipt)).variances]
if __name__=="__main__":server.run(transport="stdio")
