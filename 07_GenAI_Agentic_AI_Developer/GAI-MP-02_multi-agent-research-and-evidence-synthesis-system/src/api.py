import time, uuid
from fastapi import FastAPI, HTTPException, Request
from src.observability import log_event
from langgraph.types import Command
from src.models import ResearchBrief
from src.workflow import build_workflow

app=FastAPI(title="Northstar Research and Evidence System",version="0.1.0")
workflow=build_workflow()

@app.middleware("http")
async def request_trace(request: Request, call_next):
    request_id=uuid.uuid4().hex
    started=time.perf_counter()
    response=await call_next(request)
    log_event("http_request", request_id=request_id, method=request.method,
        path=request.url.path, status_code=response.status_code,
        latency_ms=round((time.perf_counter()-started)*1000,2))
    response.headers["X-Request-ID"]=request_id
    return response

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/research")
def start_research(brief: ResearchBrief):
    thread_id="research-"+__import__("uuid").uuid4().hex
    try:
        result=workflow.invoke({"brief":brief.model_dump()},
            config={"configurable":{"thread_id":thread_id}})
        pending=result.get("__interrupt__",[])
        return {"thread_id":thread_id,"status":"awaiting_review" if pending else result.get("status","completed"),
                "review":pending[0].value if pending else None,"report":result.get("report")}
    except Exception as exc:
        raise HTTPException(status_code=400,detail=str(exc)) from exc

@app.post("/research/{thread_id}/review")
def review_research(thread_id: str, decision: dict):
    action=decision.get("decision")
    if action not in {"approve","reject","request_more"}:
        raise HTTPException(status_code=422,detail="decision must be approve, reject or request_more")
    try:
        result=workflow.invoke(Command(resume={"decision":action}),
            config={"configurable":{"thread_id":thread_id}})
        pending=result.get("__interrupt__",[])
        return {"thread_id":thread_id,"status":"awaiting_review" if pending else result.get("status"),
                "review":pending[0].value if pending else None,"report":result.get("report")}
    except Exception as exc:
        raise HTTPException(status_code=400,detail=str(exc)) from exc
