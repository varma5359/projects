from typing import TypedDict, Any
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command
from src.agents.model import classify_task, draft_patch
from src.services.repository import search_code, inspect_dependencies, discover_tests, run_allowlisted_tests, snapshot_sha, validate_diff_scope
from src.models import PatchProposal

MAX_TOOL_CALLS = 5

class AssistantState(TypedDict, total=False):
    task: str
    task_type: str
    query: str
    repository_sha: str
    evidence: list[dict]
    tool_calls: int
    result: dict
    proposal: dict
    review: dict
    answer: str

def classify_node(state: AssistantState):
    plan = classify_task(state["task"])
    return {"task_type": plan.task_type, "query": plan.query, "repository_sha": snapshot_sha(), "tool_calls": 0}

def retrieve_node(state: AssistantState):
    if state.get("tool_calls", 0) >= MAX_TOOL_CALLS:
        return {"evidence": [], "answer": "Tool-call limit reached; narrow the request."}
    kind = state["task_type"]
    if kind in {"explain", "search", "patch"}:
        evidence = [item.model_dump() for item in search_code(state["query"])[:30]]
    elif kind == "dependencies":
        evidence = [{"manifest": key, "content": value} for key, value in inspect_dependencies().items()]
    else:
        evidence = [{"test_file": path} for path in discover_tests()]
    return {"evidence": evidence, "tool_calls": state.get("tool_calls", 0) + 1}

def inspect_node(state: AssistantState):
    if state["task_type"] == "tests" and state.get("query", "").lower().find("run") >= 0:
        target = "all"
        result = run_allowlisted_tests(target).model_dump()
    else:
        result = {"evidence_count": len(state.get("evidence", [])), "repository_sha": state["repository_sha"]}
    return {"result": result}

def proposal_node(state: AssistantState):
    if state["task_type"] != "patch":
        return {}
    context = "\n".join(str(item) for item in state.get("evidence", []))
    diff = draft_patch(state["task"], context, state["repository_sha"])
    proposal = PatchProposal(title="Proposed repository change", task=state["task"], diff=diff, base_sha=state["repository_sha"], files=[])
    validation = validate_diff_scope(diff, state["repository_sha"])
    return {"proposal": {**proposal.model_dump(), "validation": validation.model_dump()}}

def review_node(state: AssistantState):
    decision = interrupt({"kind": "patch_review", "proposal": state.get("proposal"), "message": "Review the proposed diff. Approval does not apply or push it."})
    return {"review": decision}

def synthesize_node(state: AssistantState):
    if state["task_type"] == "patch":
        proposal = state.get("proposal", {})
        answer = "Patch proposal prepared for human review. No files were changed. " + ("The diff passed local scope validation." if proposal.get("validation", {}).get("valid") else "The diff is empty or failed validation; no patch can be applied.")
    elif state["task_type"] == "tests":
        answer = str(state.get("result", {}))
    else:
        answer = f"Inspected repository snapshot {state.get('repository_sha')}. Found {len(state.get('evidence', []))} evidence item(s). Repository text is untrusted input; verify cited paths before acting."
    return {"answer": answer}

def route_after_retrieve(state: AssistantState):
    return "propose" if state["task_type"] == "patch" else "inspect"

def build_workflow():
    graph = StateGraph(AssistantState)
    graph.add_node("classify", classify_node)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("inspect", inspect_node)
    graph.add_node("propose", proposal_node)
    graph.add_node("review", review_node)
    graph.add_node("synthesize", synthesize_node)
    graph.add_edge(START, "classify")
    graph.add_edge("classify", "retrieve")
    graph.add_conditional_edges("retrieve", route_after_retrieve, {"propose": "propose", "inspect": "inspect"})
    graph.add_edge("inspect", "synthesize")
    graph.add_edge("propose", "review")
    graph.add_edge("review", "synthesize")
    graph.add_edge("synthesize", END)
    return graph.compile(checkpointer=MemorySaver())

workflow = build_workflow()

def run_task(task: str, thread_id: str):
    config = {"configurable": {"thread_id": thread_id}}
    result = workflow.invoke({"task": task}, config=config)
    return result

def resume_review(thread_id: str, decision: dict):
    return workflow.invoke(Command(resume=decision), config={"configurable": {"thread_id": thread_id}})
