from decimal import Decimal
from src.models import InvoiceExtraction,PurchaseOrder,GoodsReceipt
from src.services.reconciliation import reconcile
def make_invoice(**updates):
 data={"supplier_id":"SUP-100","supplier_name":"Northwind","invoice_number":"INV-TEST","invoice_date":"2026-12-01","currency":"USD","po_number":"PO-7001","line_items":[{"description":"Paper","item_code":"PAPER-A4","quantity":"10","unit_price":"24","tax_rate":"8.25","line_total":"240"}],"subtotal":"240","tax_total":"19.8","total":"259.8","source_document":"test.txt","confidence":0.99}
 data.update(updates);return InvoiceExtraction.model_validate(data)
def fixtures(received="10"):
 po=PurchaseOrder.model_validate({"po_number":"PO-7001","supplier_id":"SUP-100","currency":"USD","lines":[{"item_code":"PAPER-A4","description":"Paper","quantity":"10","unit_price":"24","tax_rate":"8.25"}]})
 receipt=GoodsReceipt.model_validate({"receipt_number":"GR-1","po_number":"PO-7001","supplier_id":"SUP-100","lines":[{"item_code":"PAPER-A4","received_quantity":received}]})
 return po,receipt
def test_clean_invoice_matches():
 po,receipt=fixtures();result=reconcile(make_invoice(),po,receipt)
 assert result.status=="matched" and not result.variances
def test_price_and_over_receipt_are_flagged():
 po,receipt=fixtures("8")
 invoice=make_invoice(line_items=[{"description":"Paper","item_code":"PAPER-A4","quantity":"10","unit_price":"26","tax_rate":"8.25","line_total":"260"}])
 assert {v.code for v in reconcile(invoice,po,receipt).variances}=={"PRICE_VARIANCE","OVER_RECEIPT"}
def test_currency_and_low_confidence_are_flagged():
 po,receipt=fixtures()
 assert {v.code for v in reconcile(make_invoice(currency="EUR",confidence=0.4),po,receipt).variances}=={"CURRENCY_MISMATCH","LOW_CONFIDENCE"}
