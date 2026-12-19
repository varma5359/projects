from fastapi import FastAPI, HTTPException
from knowledge_assistant.models import QuestionRequest
from knowledge_assistant.retrieval import KnowledgeBase
from knowledge_assistant.workflow import answer_question

app = FastAPI(title="Meridian Knowledge Assistant", version="0.1.0")
knowledge = KnowledgeBase()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(request: QuestionRequest):
    try:
        return answer_question(request, knowledge).model_dump()
    except (ValueError, LookupError) as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(status_code=503, detail="Knowledge service is unavailable.") from error
