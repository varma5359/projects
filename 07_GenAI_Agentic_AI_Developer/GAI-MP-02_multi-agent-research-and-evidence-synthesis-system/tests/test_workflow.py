from src.workflow import extract_evidence, verify_claims, route_review

def test_extractor_keeps_source_provenance():
    source={"source_id":"S1","url":"https://research.example.org/a","title":"Test",
            "passage":"Grid connection delays are a major barrier. Renewable capacity increased in the sample."}
    result=extract_evidence({"sources":[source]})
    assert len(result["claims"]) == 2
    assert result["claims"][0]["source_id"]=="S1"
    assert result["claims"][0]["quote"] in source["passage"]

def test_verifier_rejects_fabricated_quote():
    claim={"claim_id":"C1","source_id":"S1","quote":"Invented result"}
    result=verify_claims({"sources":[{"source_id":"S1","passage":"Actual source text."}],"claims":[claim]})
    assert result["assessments"][0]["status"]=="unsupported"

def test_review_loop_is_bounded():
    assert route_review({"review":{"decision":"request_more"},"round":1})=="more"
    assert route_review({"review":{"decision":"request_more"},"round":2})=="reject"
    assert route_review({"review":{"decision":"approve"},"round":1})=="publish"
    assert route_review({"review":{"decision":"reject"},"round":1})=="reject"
