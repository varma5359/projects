from knowledge_assistant.models import QuestionRequest, UserContext
from knowledge_assistant.workflow import answer_question

class FakeKnowledge:
    def search(self, query, user, top_k=8):
        if "pump" not in query.lower():
            return []
        return [{
            "chunk_id":"pump_restart_sop:1:0","document_id":"pump_restart_sop",
            "title":"Pump Restart SOP","version":"2","department":"maintenance",
            "classification":"internal","groups":["maintenance"],"page":1,
            "section":"Pre-start inspection",
            "text":"Confirm maintenance is complete, guards are installed and the work area is clear.",
            "score":0.9
        }]

def make_request(question):
    return QuestionRequest(question=question, user=UserContext(
        user_id="sam", department="maintenance", groups=["maintenance"], clearance="internal"))

def test_workflow_returns_cited_extract_without_api_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    answer = answer_question(make_request("What should I check before a pump restart?"), FakeKnowledge())
    assert answer.abstain is False
    assert answer.mode == "extractive"
    assert answer.citations[0].document_id == "pump_restart_sop"

def test_workflow_abstains_when_no_evidence(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    answer = answer_question(make_request("What is the cafeteria menu tomorrow?"), FakeKnowledge())
    assert answer.abstain is True
    assert answer.citations == []
