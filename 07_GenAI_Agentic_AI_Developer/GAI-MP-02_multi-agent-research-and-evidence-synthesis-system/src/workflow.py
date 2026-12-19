from typing import TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt
from src.agents import create_research_plan, synthesize_report, choose_search_queries
from src.config import MAX_ROUNDS
from src.models import ResearchBrief, EvidenceClaim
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
    return {"sources":sources[:brief.max_sources],"round":round_no}

def extract_evidence(state):
    claims=[]
    for source in state.get("sources",[]):
        import re
        sentences=[part.strip() for part in re.split(r"(?<=[.!?])\\s+", source["passage"]) if len(part.strip())>30]
        for index,sentence in enumerate(sentences):
            claim_id=f'{source["source_id"]}-C{index+1}'
            claims.append(EvidenceClaim(claim_id=claim_id,text=sentence,source_id=source["source_id"],
                source_url=source["url"],source_title=source["title"],quote=sentence).model_dump())
    return {"claims":claims}

def verify_claims(state):
    sources={item["source_id"]:item for item in state.get("sources",[])}
    assessments=[]
    for claim in state.get("claims",[]):
        source=sources.get(claim["source_id"])
        supported=bool(source and claim["quote"] in source["passage"])
        assessments.append({"claim_id":claim["claim_id"],"status":"supported" if supported else "unsupported",
                            "explanation":"Exact extracted quote matched source passage." if supported else "Quote did not match source passage."})
    return {"assessments":assessments}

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
                    ("verify",verify_claims),("draft",draft_report),("review",review_draft),
                    ("more",request_more),("publish",publish),("reject",reject)]:
        graph.add_node(name,fn)
    graph.add_edge(START,"plan")
    graph.add_edge("plan","research")
    graph.add_edge("research","extract")
    graph.add_edge("extract","verify")
    graph.add_edge("verify","draft")
    graph.add_edge("draft","review")
    graph.add_conditional_edges("review",route_review,{"publish":"publish","more":"more","reject":"reject"})
    graph.add_edge("more","research")
    graph.add_edge("publish",END)
    graph.add_edge("reject",END)
    return graph.compile(checkpointer=MemorySaver())
