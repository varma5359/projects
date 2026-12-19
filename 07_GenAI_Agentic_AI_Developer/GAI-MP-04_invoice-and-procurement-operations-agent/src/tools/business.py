from src.services.repository import lookup_supplier,fetch_purchase_order,fetch_goods_receipt
def lookup_supplier_tool(supplier_id):return lookup_supplier(supplier_id)
def fetch_purchase_order_tool(po_number,supplier_id):return fetch_purchase_order(po_number,supplier_id).model_dump(mode="json")
def fetch_goods_receipt_tool(po_number,supplier_id):return fetch_goods_receipt(po_number,supplier_id).model_dump(mode="json")
