from typing import TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt
from src.agents import create_research_plan, synthesize_report, choose_search_queries
from src.config import MAX_ROUNDS
from src.models import ResearchBrief, ResearchReport
from src.mcp_client import call_tool

class ResearchState(TypedDict, total=False):
    brief: dict
    plan: dict
    sources: list[dict]
    claims: list[dict]
    assessments: list[dict]
    report: dict
    round: int
    review: dict
    status: str
    coverage: dict

def plan_research(state):
    brief=ResearchBrief.model_validate(state["brief"])
    return {"plan":create_research_plan(brief).model_dump(),"round":0}

def collect_sources(state):
    brief=ResearchBrief.model_validate(state["brief"])
    round_no=state.get("round",0)+1
    sources=list(state.get("sources",[]))
    brief_queries = state["plan"]["search_queries"] + choose_search_queries(brief.question)
    for query in list(dict.fromkeys(brief_queries))[:3]:
        found=call_tool("search_sources",{
            "query":query,"allowed_domains":brief.allowed_domains,
            "excluded_domains":brief.excluded_domains,"date_from":brief.date_from,
            "date_to":brief.date_to,"max_sources":brief.max_sources
        })
        for item in found:
            if item.get("source_id") not in {source["source_id"] for source in sources}:
                opened=call_tool("open_source",{
                    "source_id":item["source_id"],"allowed_domains":brief.allowed_domains,
                    "excluded_domains":brief.excluded_domains,"date_from":brief.date_from,
                    "date_to":brief.date_to
                })
                if "error" not in opened:
                    sources.append(opened)
        if len(sources)>=brief.max_sources:
            break
    coverage=call_tool("calculate_source_coverage", {
        "expected_topics": state["plan"]["search_queries"],
        "source_passages": [item["passage"] for item in sources]
    })
    return {"sources":sources[:brief.max_sources],"round":round_no,"coverage":coverage}

def extract_evidence(state):
    claims=[]
    for source in state.get("sources",[]):
        extracted=call_tool("extract_claims", {"source":source})
        claims.extend(extracted)
    return {"claims":claims}

def verify_claims(state):
    assessments=call_tool("compare_claims", {
        "claims":state.get("claims",[]), "sources":state.get("sources",[])
    })
    return {"assessments":assessments}

def route_verification(state):
    return "draft" if any(item.get("status") == "supported" for item in state.get("assessments", [])) else "abstain"

def abstain_report(state):
    brief=ResearchBrief.model_validate(state["brief"])
    report=ResearchReport(
        title=f"Research brief: {brief.question[:80]}",
        paragraphs=[], evidence_claim_ids=[], status="abstained",
        limitations=["No verified supporting claims were available", "Do not publish without additional evidence"]
    )
    return {"report": report.model_dump(), "status": "abstained"}

def review_draft(state):
    decision=interrupt({
        "message":"Review the research draft before publication.",
        "choices":["approve","request_more","reject"],
        "source_count":len(state.get("sources",[])),
        "claim_count":len(state.get("claims",[])),
        "draft":state.get("report",{})
    })
    return {"review":decision,"status":decision.get("decision","reject")}

def route_review(state):
    decision=state.get("review",{}).get("decision","reject")
    if decision=="approve":
        return "publish"
    if decision=="request_more" and state.get("round",0)<MAX_ROUNDS:
        return "more"
    return "reject"

def draft_report(state):
    brief=ResearchBrief.model_validate(state["brief"])
    report=synthesize_report(brief,state.get("claims",[]),state.get("assessments",[]))
    return {"report":report.model_dump()}

def request_more(state):
    return {"plan":{**state["plan"],"search_queries":state["plan"]["search_queries"]+
        ["additional evidence "+ResearchBrief.model_validate(state["brief"]).question]}}

def publish(state):
    report=dict(state["report"])
    report["status"]="approved"
    return {"report":report,"status":"approved"}

def reject(state):
    report=dict(state.get("report",{}))
    report["status"]="rejected"
    return {"report":report,"status":"rejected"}

def build_workflow():
    graph=StateGraph(ResearchState)
    for name,fn in [("plan",plan_research),("research",collect_sources),("extract",extract_evidence),
                    ("verify",verify_claims),("abstain",abstain_report),("draft",draft_report),("review",review_draft),
                    ("more",request_more),("publish",publish),("reject",reject)]:
        graph.add_node(name,fn)
    graph.add_edge(START,"plan")
    graph.add_edge("plan","research")
    graph.add_edge("research","extract")
    graph.add_edge("extract","verify")
    graph.add_conditional_edges("verify",route_verification,{"draft":"draft","abstain":"abstain"})
    graph.add_edge("abstain",END)
    graph.add_edge("draft","review")
    graph.add_conditional_edges("review",route_review,{"publish":"publish","more":"more","reject":"reject"})
    graph.add_edge("more","research")
    graph.add_edge("publish",END)
    graph.add_edge("reject",END)
    return graph.compile(checkpointer=MemorySaver())
