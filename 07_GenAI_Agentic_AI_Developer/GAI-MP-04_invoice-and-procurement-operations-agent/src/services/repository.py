import json
from pathlib import Path
from src.config import DATA_DIR
from src.models import PurchaseOrder,GoodsReceipt
def load_json(name):
 return json.loads((DATA_DIR/name).read_text(encoding="utf-8"))
def lookup_supplier(supplier_id):
 for item in load_json("suppliers.json"):
  if item["supplier_id"]==supplier_id:return item
 raise ValueError("Supplier not found")
def fetch_purchase_order(po_number,supplier_id):
 for item in load_json("purchase_orders.json"):
  if item["po_number"]==po_number and item["supplier_id"]==supplier_id:return PurchaseOrder.model_validate(item)
 raise ValueError("Purchase order not found for supplier")
def fetch_goods_receipt(po_number,supplier_id):
 for item in load_json("goods_receipts.json"):
  if item["po_number"]==po_number and item["supplier_id"]==supplier_id:return GoodsReceipt.model_validate(item)
 raise ValueError("Goods receipt not found for supplier")
def find_invoice(document_id):
 root=(DATA_DIR/"invoices").resolve()
 path=(root/document_id).resolve()
 if root not in path.parents or not path.is_file():raise ValueError("Invoice document not found")
 if path.suffix.lower() not in {".txt",".pdf",".png",".jpg",".jpeg"}:raise ValueError("Unsupported demo invoice format")
 return path
