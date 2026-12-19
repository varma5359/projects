from src.mcp_server import extract_claims, compare_claims, calculate_source_coverage

def test_extractor_keeps_source_provenance():
    source={"source_id":"S1","url":"https://research.example.org/a","title":"Test",
            "passage":"Grid connection delays are a major barrier. Renewable capacity increased in the sample."}
    claims=extract_claims(source)
    assert len(claims)==2
    assert claims[0]["source_id"]=="S1"
    assert claims[0]["quote"] in source["passage"]

def test_verifier_rejects_fabricated_quote():
    claim={"claim_id":"C1","source_id":"S1","quote":"Invented result","text":"Invented result"}
    result=compare_claims([claim],[{"source_id":"S1","passage":"Actual source text."}])
    assert result[0]["status"]=="unsupported"

def test_comparator_flags_opposing_claims():
    claims=[
      {"claim_id":"C1","source_id":"S1","quote":"Renewable capacity increased by 12 percent.","text":"Renewable capacity increased by 12 percent."},
      {"claim_id":"C2","source_id":"S2","quote":"Renewable capacity decreased by 12 percent.","text":"Renewable capacity decreased by 12 percent."}
    ]
    sources=[{"source_id":"S1","passage":claims[0]["quote"]},{"source_id":"S2","passage":claims[1]["quote"]}]
    result=compare_claims(claims,sources)
    assert all(item["status"]=="conflicting" for item in result)

def test_coverage_reports_missing_topics():
    result=calculate_source_coverage(["grid queue","battery storage"],["Grid queue delays remain a constraint."])
    assert result["covered"]==["grid queue"]
    assert result["missing"]==["battery storage"]

def test_verification_routes_unsupported_evidence_to_abstention():
    from src.workflow import route_verification
    assert route_verification({"assessments":[{"status":"unsupported"}]})=="abstain"
    assert route_verification({"assessments":[{"status":"conflicting"}]})=="abstain"
    assert route_verification({"assessments":[{"status":"supported"}]})=="draft"
