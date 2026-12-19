from uuid import uuid4
from fastapi import FastAPI,Header,HTTPException
from src.models import IntakeRequest,ReviewRequest
from src.workflows.graph import process_invoice,resume_invoice
app=FastAPI(title="Cedarline Invoice and Procurement Agent",version="0.1.0")
@app.get("/health")
def health():return {"status":"ok"}
@app.post("/invoices/process")
def process(request:IntakeRequest,x_actor_role:str=Header(default="ap")):
 try:
  thread_id=str(uuid4());return {"thread_id":thread_id,"state":process_invoice(request.document_id,thread_id,x_actor_role)}
 except PermissionError as exc:raise HTTPException(status_code=403,detail=str(exc)) from exc
 except Exception as exc:raise HTTPException(status_code=400,detail="Invoice processing failed; inspect exception queue") from exc
@app.post("/invoices/{thread_id}/review")
def review(thread_id:str,request:ReviewRequest,x_actor_role:str=Header(default="ap")):
 try:return {"thread_id":thread_id,"state":resume_invoice(thread_id,request.decision,request.reviewer_id,x_actor_role)}
 except PermissionError as exc:raise HTTPException(status_code=403,detail=str(exc)) from exc
 except Exception as exc:raise HTTPException(status_code=400,detail="Review could not be completed") from exc
