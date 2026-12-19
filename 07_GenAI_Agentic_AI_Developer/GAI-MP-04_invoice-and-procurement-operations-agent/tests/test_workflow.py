from fastapi.testclient import TestClient
from src.api.app import app
def test_health():assert TestClient(app).get("/health").json()["status"]=="ok"
def test_non_reviewer_cannot_approve():
 response=TestClient(app).post("/invoices/unknown/review",json={"decision":"approve","reviewer_id":"ap-user"})
 assert response.status_code==403
def test_review_schema_rejects_unknown_decision():
 response=TestClient(app).post("/invoices/unknown/review",json={"decision":"maybe","reviewer_id":"finance"},headers={"X-Actor-Role":"reviewer"})
 assert response.status_code==422
