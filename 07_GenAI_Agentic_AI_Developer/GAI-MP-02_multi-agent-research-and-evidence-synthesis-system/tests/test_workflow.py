from src.workflow import extract_evidence, verify_claims, evidence_is_sufficient
from src.models import ResearchBrief

def test_extractor_keeps_source_provenance():
    source={"source_id":"S1","url":"https://research.example.org/a","title":"Test",
            "passage":"Grid connection delays are a major barrier for renewable projects."}
    result=extract_evidence({"sources":[source]})
    assert result["claims"][0]["source_id"]=="S1"
    assert result["claims"][0]["quote"] in source["passage"]

def test_verifier_rejects_fabricated_quote():
    claim={"claim_id":"C1","source_id":"S1","quote":"Invented result"}
    result=verify_claims({"sources":[{"source_id":"S1","passage":"Actual source text."}],"claims":[claim]})
    assert result["assessments"][0]["status"]=="unsupported"

def test_source_sufficiency_requires_matching_terms():
    from src.workflow import check_evidence
    assert check_evidence({"brief":{"question":"How does renewable generation capacity change?"},
        "sources":[{"passage":"renewable generation capacity increased by 12 percent"}]})=="generate"
