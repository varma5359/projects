from fastapi.testclient import TestClient
from src.api.app import app
from src.workflows.graph import process_invoice,resume_invoice
def test_health():assert TestClient(app).get("/health").json()["status"]=="ok"
def test_non_reviewer_cannot_approve():
 response=TestClient(app).post("/invoices/unknown/review",json={"decision":"approve","reviewer_id":"ap-user"})
 assert response.status_code==403
def test_review_schema_rejects_unknown_decision():
 response=TestClient(app).post("/invoices/unknown/review",json={"decision":"maybe","reviewer_id":"finance"},headers={"X-Actor-Role":"reviewer"})
 assert response.status_code==422
def test_graph_pauses_and_resumes_only_after_reviewer(tmp_path,monkeypatch):
 monkeypatch.setattr("src.services.cases.DB_PATH",tmp_path/"cases.sqlite3")
 monkeypatch.setenv("PROCUREMENT_DB_PATH",str(tmp_path/"cases.sqlite3"))
 thread="invoice-review-test"
 paused=process_invoice("INV-1001.txt",thread,"ap")
 assert "__interrupt__" in paused
 finished=resume_invoice(thread,"approve","finance-reviewer","reviewer")
 assert finished["result"]["case"]["status"]=="payable_prepared"
 assert "No payment was initiated" in finished["result"]["note"]

def test_reviewer_cannot_submit_new_invoice_for_processing():
 response=TestClient(app).post("/invoices/process",json={"document_id":"INV-1001.txt"},headers={"X-Actor-Role":"reviewer"})
 assert response.status_code==403

def test_missing_purchase_order_becomes_review_exception(tmp_path,monkeypatch):
 import json
 from pathlib import Path
 import src.services.repository as repository
 from src.workflows.graph import process_invoice
 data=tmp_path/"data"
 (data/"invoices").mkdir(parents=True)
 (data/"invoices"/"missing-po.txt").write_text(
  "SYNTHETIC\nINVOICE_JSON: "+json.dumps({
   "supplier_id":"SUP-100","supplier_name":"Northwind Office Supply","invoice_number":"INV-MISSING-PO",
   "invoice_date":"2026-12-01","currency":"USD","po_number":"PO-NOT-FOUND",
   "line_items":[{"description":"Paper","item_code":"PAPER-A4","quantity":"1","unit_price":"24","tax_rate":"8.25","line_total":"24"}],
   "subtotal":"24","tax_total":"1.98","total":"25.98","source_page":1,"confidence":0.99
  }),encoding="utf-8")
 (data/"suppliers.json").write_text(json.dumps([{"supplier_id":"SUP-100","name":"Northwind Office Supply","status":"active"}]))
 (data/"purchase_orders.json").write_text("[]")
 (data/"goods_receipts.json").write_text("[]")
 (data/"processed_invoices.json").write_text("[]")
 monkeypatch.setattr(repository,"DATA_DIR",data)
 monkeypatch.setenv("PROCUREMENT_DATA_DIR",str(data))
 monkeypatch.setenv("PROCUREMENT_DB_PATH",str(tmp_path/"cases.sqlite3"))
 monkeypatch.setattr("src.services.cases.DB_PATH",tmp_path/"cases.sqlite3")
 result=process_invoice("missing-po.txt","missing-po-thread","ap")
 assert "__interrupt__" in result
 assert result["approval_case"]["evidence"]["match"]["variances"][0]["code"]=="MISSING_PO"

def test_incomplete_extraction_requires_rejection_and_cannot_prepare_payable(tmp_path,monkeypatch):
 import json
 import pytest
 import src.services.repository as repository
 from src.workflows.graph import process_invoice,resume_invoice
 data=tmp_path/"data"
 (data/"invoices").mkdir(parents=True)
 (data/"invoices"/"partial.txt").write_text(
  "SYNTHETIC\nINVOICE_JSON: "+json.dumps({"supplier_id":"SUP-100","supplier_name":"Northwind"}),encoding="utf-8"
 )
 monkeypatch.setattr(repository,"DATA_DIR",data)
 monkeypatch.setenv("PROCUREMENT_DATA_DIR",str(data))
 monkeypatch.setenv("PROCUREMENT_DB_PATH",str(tmp_path/"cases.sqlite3"))
 monkeypatch.setattr("src.services.cases.DB_PATH",tmp_path/"cases.sqlite3")
 paused=process_invoice("partial.txt","partial-extraction-thread","ap")
 assert "__interrupt__" in paused
 assert paused["approval_case"]["invoice_number"] is None
 with pytest.raises(ValueError,match="validated fields"):
  resume_invoice("partial-extraction-thread","approve","finance-reviewer","reviewer")
 rejected=resume_invoice("partial-extraction-thread","reject","finance-reviewer","reviewer")
 assert rejected["result"]["case"]["status"]=="rejected"
