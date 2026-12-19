from fastapi.testclient import TestClient
from src.api.app import app

def test_health_endpoint():
    assert TestClient(app).get("/health").json()=={"status":"ok"}

def test_task_requires_valid_request():
    response=TestClient(app).post("/assistant/tasks",json={"task":"x"})
    assert response.status_code==422

def test_review_rejects_unknown_decision():
    response=TestClient(app).post("/assistant/tasks/not-a-thread/review",json={"decision":"maybe"},headers={"X-Actor-Role":"reviewer"})
    assert response.status_code==422

def test_developer_cannot_execute_tests():
    response=TestClient(app).post("/assistant/tasks",json={"task":"Run all tests"})
    assert response.status_code==403

def test_only_reviewer_can_submit_review():
    response=TestClient(app).post("/assistant/tasks/not-a-thread/review",json={"decision":"approve"})
    assert response.status_code==403
