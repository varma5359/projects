from knowledge_assistant.models import QuestionRequest, UserContext
from knowledge_assistant.workflow import AnswerDraft, answer_question, validate_citations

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

def test_workflow_abstains_when_exact_value_is_not_in_evidence(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    answer = answer_question(make_request("What is the exact pressure limit for every pump?"), FakeKnowledge())
    assert answer.abstain is True

def test_blank_question_is_rejected_before_retrieval(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    answer = answer_question(make_request("     "), FakeKnowledge())
    assert answer.abstain is True
    assert "specific question" in answer.answer.lower()

def test_citation_must_match_source_quote():
    evidence = [{"document_id":"pump_restart_sop","version":"2","text":"The work area must be clear."}]
    good = AnswerDraft(answer="Keep the area clear.", citations=[{
        "document_id":"pump_restart_sop","title":"Pump SOP","version":"2","quote":"The work area must be clear."
    }])
    bad = AnswerDraft(answer="The area is clear.", citations=[{
        "document_id":"pump_restart_sop","title":"Pump SOP","version":"2","quote":"The pump is safe."
    }])
    assert len(validate_citations(good, evidence)) == 1
    assert validate_citations(bad, evidence) == []
