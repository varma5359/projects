from uuid import uuid4
import time
from fastapi import FastAPI, Header, HTTPException
from src.models import TaskRequest
from src.workflows.graph import run_task, resume_review
from src.observability.audit import record_event

app = FastAPI(title="BlueOak Repository Assistant", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/assistant/tasks")
def create_task(request: TaskRequest, x_correlation_id: str | None = Header(default=None), x_actor_role: str = Header(default="developer")):
    if x_actor_role not in {"developer", "maintainer", "reviewer"}:
        raise HTTPException(status_code=403, detail="Unknown actor role")
    thread_id = str(uuid4())
    correlation_id = x_correlation_id or str(uuid4())
    record_event("task_started", correlation_id, {"repository": request.repository})
    started = time.perf_counter()
    try:
        result = run_task(request.task, thread_id, correlation_id, x_actor_role)
    except PermissionError as exc:
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except Exception as exc:
        record_event("task_failed", correlation_id, {"error_type": type(exc).__name__})
        raise HTTPException(status_code=400, detail="Unable to process repository task") from exc
    record_event("task_paused_or_completed", correlation_id, {"thread_id": thread_id, "latency_ms": round((time.perf_counter() - started) * 1000, 2)})
    return {"thread_id": thread_id, "correlation_id": correlation_id, "state": result}

@app.post("/assistant/tasks/{thread_id}/review")
def review_task(thread_id: str, decision: dict, x_actor_role: str = Header(default="developer")):
    if x_actor_role != "reviewer":
        raise HTTPException(status_code=403, detail="Only a reviewer may record a patch review decision")
    if decision.get("decision") not in {"approve", "reject"}:
        raise HTTPException(status_code=422, detail="Decision must be approve or reject")
    try:
        result = resume_review(thread_id, decision)
        return {"thread_id": thread_id, "state": result, "note": "Review records a decision only; it never applies a patch."}
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Unable to resume review") from exc
