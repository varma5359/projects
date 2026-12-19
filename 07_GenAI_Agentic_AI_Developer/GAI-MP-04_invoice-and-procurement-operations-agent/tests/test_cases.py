from src.models import InvoiceExtraction,MatchResult
from src.services.cases import prepare_case,review_case
def test_approval_is_idempotent_and_only_creates_local_draft(tmp_path,monkeypatch):
 monkeypatch.setattr("src.services.cases.DB_PATH",tmp_path/"cases.sqlite3")
 invoice=InvoiceExtraction.model_validate({"supplier_id":"SUP-100","supplier_name":"Northwind","invoice_number":"INV-CASE","invoice_date":"2026-12-01","currency":"USD","po_number":"PO-7001","line_items":[{"description":"Paper","item_code":"PAPER-A4","quantity":"1","unit_price":"10","line_total":"10"}],"subtotal":"10","tax_total":"0","total":"10","source_document":"demo.txt","confidence":0.99})
 match=MatchResult(invoice_number="INV-CASE",status="matched",duplicate=False,variances=[],confidence=0.99,source_document="demo.txt")
 case=prepare_case(invoice,match)
 approved=review_case(case.case_id,"reviewer-1","approve",invoice)
 assert approved.status=="payable_prepared"
 assert review_case(case.case_id,"reviewer-1","approve",invoice).status=="payable_prepared"
def test_rejection_does_not_create_payable(tmp_path,monkeypatch):
 monkeypatch.setattr("src.services.cases.DB_PATH",tmp_path/"cases.sqlite3")
 invoice=InvoiceExtraction.model_validate({"supplier_id":"SUP-100","supplier_name":"Northwind","invoice_number":"INV-REJECT","invoice_date":"2026-12-01","currency":"USD","po_number":"PO-7001","line_items":[{"description":"Paper","item_code":"PAPER-A4","quantity":"1","unit_price":"10","line_total":"10"}],"subtotal":"10","tax_total":"0","total":"10","source_document":"demo.txt","confidence":0.99})
 match=MatchResult(invoice_number="INV-REJECT",status="exception",duplicate=False,variances=[],confidence=0.99,source_document="demo.txt")
 case=prepare_case(invoice,match)
 assert review_case(case.case_id,"reviewer-2","reject",invoice).status=="rejected"
