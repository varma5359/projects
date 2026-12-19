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
 thread="invoice-review-test"
 paused=process_invoice("INV-1001.txt",thread,"ap")
 assert "__interrupt__" in paused
 finished=resume_invoice(thread,"approve","finance-reviewer","reviewer")
 assert finished["result"]["case"]["status"]=="payable_prepared"
 assert "No payment was initiated" in finished["result"]["note"]
