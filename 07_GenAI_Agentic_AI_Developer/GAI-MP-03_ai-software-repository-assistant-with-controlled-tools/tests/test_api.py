from fastapi.testclient import TestClient
from src.api.app import app

def test_health_endpoint():
    assert TestClient(app).get("/health").json()=={"status":"ok"}

def test_task_requires_valid_request():
    response=TestClient(app).post("/assistant/tasks",json={"task":"x"})
    assert response.status_code==422

def test_review_rejects_unknown_decision():
    response=TestClient(app).post("/assistant/tasks/not-a-thread/review",json={"decision":"maybe"})
    assert response.status_code==422
