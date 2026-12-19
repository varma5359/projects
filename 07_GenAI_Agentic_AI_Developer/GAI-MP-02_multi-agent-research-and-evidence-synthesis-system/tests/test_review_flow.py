from langgraph.types import Command
import src.workflow as workflow

def test_graph_pauses_and_resumes_for_human_approval(monkeypatch):
    sources=[
      {"source_id":"S1","url":"https://research.example.org/a","title":"Renewable Outlook",
       "publisher":"Synthetic Registry","publication_date":"2026-03-01","accessed_at":"2026-12-19",
       "passage":"Renewable generation capacity increased by 12 percent in the sample. Grid connection delays remained a major constraint."},
      {"source_id":"S2","url":"https://policy.example.org/b","title":"Grid Queue Review",
       "publisher":"Synthetic Registry","publication_date":"2026-04-01","accessed_at":"2026-12-19",
       "passage":"Grid connection delays remain a major barrier for renewable projects."}
    ]
    def fake_tool(name,args):
        if name=="search_sources": return sources
        if name=="open_source": return next(x for x in sources if x["source_id"]==args["source_id"])
        if name=="calculate_source_coverage": return {"covered":[],"missing":[],"coverage":0.0}
        if name=="extract_claims":
            import re
            return [{"claim_id":f'{args["source"]["source_id"]}-C{i+1}',"text":s,"source_id":args["source"]["source_id"],
                "source_url":args["source"]["url"],"source_title":args["source"]["title"],"quote":s}
                for i,s in enumerate(re.split(r"(?<=[.!?])\s+",args["source"]["passage"])) if len(s)>30]
        if name=="compare_claims":
            return [{"claim_id":c["claim_id"],"status":"supported","explanation":"Exact quote matched."}
                    for c in args["claims"]]
        raise AssertionError(name)
    monkeypatch.setattr(workflow,"call_tool",fake_tool)
    graph=workflow.build_workflow()
    config={"configurable":{"thread_id":"test-review-thread"}}
    initial=graph.invoke({"brief":{"question":"How are renewable generation and grid connection developing?",
        "date_from":"2026-01-01","date_to":"2026-12-31","max_sources":5}},config=config)
    assert initial.get("__interrupt__")
    resumed=graph.invoke(Command(resume={"decision":"approve"}),config=config)
    assert resumed["status"]=="approved"
    assert resumed["report"]["status"]=="approved"

def test_graph_abstains_without_verified_sources(monkeypatch):
    def no_sources(name,args):
        if name=="search_sources": return []
        if name=="calculate_source_coverage":
            return {"covered":[],"missing":args["expected_topics"],"coverage":0.0}
        if name=="compare_claims": return []
        raise AssertionError(f"Unexpected tool call: {name}")
    monkeypatch.setattr(workflow,"call_tool",no_sources)
    graph=workflow.build_workflow()
    result=graph.invoke({"brief":{"question":"What evidence supports this unverified claim?",
        "date_from":"2026-01-01","date_to":"2026-12-31","max_sources":4}},
        config={"configurable":{"thread_id":"test-no-evidence"}})
    assert result["status"]=="abstained"
    assert result["report"]["status"]=="abstained"
    assert not result.get("__interrupt__")
