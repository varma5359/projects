from uuid import uuid4
from fastapi import FastAPI,Header,HTTPException
from src.models import IntakeRequest,ReviewRequest
from src.workflows.graph import process_invoice,resume_invoice
from src.observability.audit import record_event
app=FastAPI(title="Cedarline Invoice and Procurement Agent",version="0.1.0")
@app.get("/health")
def health():return {"status":"ok"}
@app.post("/invoices/process")
def process(request:IntakeRequest,x_actor_role:str=Header(default="ap")):
 try:
  thread_id=str(uuid4());correlation_id=str(uuid4());record_event("invoice_processing_started",correlation_id,{"document_id":request.document_id,"actor_role":x_actor_role});result=process_invoice(request.document_id,thread_id,x_actor_role);record_event("invoice_review_checkpoint",correlation_id,{"thread_id":thread_id});return {"thread_id":thread_id,"correlation_id":correlation_id,"state":result}
 except PermissionError as exc:raise HTTPException(status_code=403,detail=str(exc)) from exc
 except Exception as exc:raise HTTPException(status_code=400,detail="Invoice processing failed; inspect exception queue") from exc
@app.post("/invoices/{thread_id}/review")
def review(thread_id:str,request:ReviewRequest,x_actor_role:str=Header(default="ap")):
 try:
  correlation_id=str(uuid4());record_event("invoice_review_submitted",correlation_id,{"thread_id":thread_id,"decision":request.decision,"reviewer_id":request.reviewer_id});result=resume_invoice(thread_id,request.decision,request.reviewer_id,x_actor_role);record_event("invoice_review_completed",correlation_id,{"thread_id":thread_id});return {"thread_id":thread_id,"correlation_id":correlation_id,"state":result}
 except PermissionError as exc:raise HTTPException(status_code=403,detail=str(exc)) from exc
 except Exception as exc:raise HTTPException(status_code=400,detail="Review could not be completed") from exc
