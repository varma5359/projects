from uuid import uuid4
from fastapi import FastAPI, Header, HTTPException
from src.models import IntakeRequest, ReviewRequest
from src.observability.audit import record_event
from src.workflows.graph import process_invoice, resume_invoice

app = FastAPI(title="Cedarline Invoice and Procurement Agent", version="0.2.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/invoices/process")
def process(request: IntakeRequest, x_actor_role: str = Header(default="ap")):
    thread_id = str(uuid4())
    correlation_id = str(uuid4())
    record_event("invoice_processing_started", correlation_id, {
        "document_id": request.document_id,
        "actor_role": x_actor_role,
    })
    try:
        result = process_invoice(
            request.document_id,
            thread_id,
            x_actor_role,
            correlation_id,
        )
        record_event("invoice_review_checkpoint", correlation_id, {"thread_id": thread_id})
        return {"thread_id": thread_id, "correlation_id": correlation_id, "state": result}
    except PermissionError as exc:
        record_event("invoice_processing_denied", correlation_id, {"reason": str(exc)})
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except Exception as exc:
        record_event("invoice_processing_failed", correlation_id, {"error_type": type(exc).__name__})
        raise HTTPException(status_code=400, detail="Invoice processing failed; inspect the review queue and application logs") from exc


@app.post("/invoices/{thread_id}/review")
def review(thread_id: str, request: ReviewRequest, x_actor_role: str = Header(default="ap")):
    correlation_id = str(uuid4())
    record_event("invoice_review_submitted", correlation_id, {
        "thread_id": thread_id,
        "decision": request.decision,
        "reviewer_id": request.reviewer_id,
        "actor_role": x_actor_role,
    })
    try:
        result = resume_invoice(
            thread_id,
            request.decision,
            request.reviewer_id,
            x_actor_role,
        )
        record_event("invoice_review_completed", correlation_id, {"thread_id": thread_id})
        return {"thread_id": thread_id, "correlation_id": correlation_id, "state": result}
    except PermissionError as exc:
        record_event("invoice_review_denied", correlation_id, {"reason": str(exc)})
        raise HTTPException(status_code=403, detail=str(exc)) from exc
    except Exception as exc:
        record_event("invoice_review_failed", correlation_id, {"error_type": type(exc).__name__})
        raise HTTPException(status_code=400, detail="Review could not be completed") from exc
