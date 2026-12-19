from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command
from src.agents.model import classify_task, draft_patch, select_and_run_tool, synthesize_answer
from src.services.repository import search_code, inspect_dependencies, discover_tests, run_allowlisted_tests, snapshot_sha, validate_diff_scope
from src.mcp_client.client import call_tool_sync
from src.models import PatchProposal
from src.observability.audit import record_event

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
    actor_role: str
    correlation_id: str

def classify_node(state: AssistantState):
    plan = classify_task(state["task"], state.get("correlation_id", "local"))
    return {"task_type": plan.task_type, "query": plan.query, "repository_sha": snapshot_sha(), "tool_calls": 0}

def retrieve_node(state: AssistantState):
    correlation_id = state.get("correlation_id", "local")
    if state.get("tool_calls", 0) >= MAX_TOOL_CALLS:
        return {"evidence": [], "result": {"error": "Tool-call limit reached; narrow the request."}}
    kind = state["task_type"]
    if kind == "tests" and any(word in state["task"].lower() for word in ("run", "execute")) and state.get("actor_role", "developer") not in {"maintainer", "reviewer"}:
        raise PermissionError("Running tests requires the maintainer or reviewer role")
    try:
        index_result = call_tool_sync("mcp_index_repository", {}, correlation_id)
        if getattr(index_result, "isError", False):
            raise RuntimeError("MCP repository index returned an error")
        index_data = getattr(index_result, "structuredContent", None) or str(index_result)
        allowed = {"explain": {"list_files", "search_code", "semantic_search_code", "read_file"}, "search": {"list_files", "search_code", "semantic_search_code", "read_file"}, "dependencies": {"inspect_dependencies"}, "tests": {"discover_tests"}, "patch": {"search_code", "read_file"}}[kind]
        if kind == "tests" and any(word in state["task"].lower() for word in ("run", "execute")):
            allowed.add("run_allowlisted_tests")
        selected = select_and_run_tool(state["task"], allowed, correlation_id)
        if selected:
            evidence = [{"tool": selected["tool"], "arguments": selected["arguments"], "result": selected["result"]}, {"tool": "mcp_index_repository", "result": index_data}]
        elif kind in {"explain", "search", "patch"}:
            result = call_tool_sync("mcp_semantic_search", {"query": state["query"], "limit": 5}, correlation_id)
            if getattr(result, "isError", False):
                raise RuntimeError("MCP semantic search returned an error")
            structured = getattr(result, "structuredContent", None)
            if structured is None:
                structured = [part.text for part in getattr(result, "content", []) if getattr(part, "text", None)]
            evidence = [{"tool": "mcp_semantic_search", "result": structured}, {"tool": "mcp_index_repository", "result": index_data}]
        elif kind == "dependencies":
            result = call_tool_sync("mcp_inspect_dependencies", {}, correlation_id)
            if getattr(result, "isError", False):
                raise RuntimeError("MCP dependency inspection returned an error")
            evidence = [{"tool": "mcp_inspect_dependencies", "result": getattr(result, "structuredContent", None) or str(result)}, {"tool": "mcp_index_repository", "result": index_data}]
        else:
            result = call_tool_sync("mcp_discover_tests", {}, correlation_id)
            if getattr(result, "isError", False):
                raise RuntimeError("MCP test discovery returned an error")
            evidence = [{"tool": "mcp_discover_tests", "result": getattr(result, "structuredContent", None) or str(result)}, {"tool": "mcp_index_repository", "result": index_data}]
        return {"evidence": evidence, "tool_calls": state.get("tool_calls", 0) + 1}
    except PermissionError:
        raise
    except Exception as exc:
        record_event("repository_tool_failure", correlation_id, {"error_type": type(exc).__name__})
        return {"evidence": [], "result": {"error": "Repository inspection tool failed or timed out; no action was taken."}, "tool_calls": state.get("tool_calls", 0) + 1}

def inspect_node(state: AssistantState):
    if state.get("result", {}).get("error"):
        return {"result": state["result"]}
    if state["task_type"] == "tests" and any(word in state.get("query", "").lower() for word in ("run", "execute")) and not any(item.get("tool") == "run_allowlisted_tests" for item in state.get("evidence", [])):
        result = run_allowlisted_tests("all").model_dump()
    else:
        result = {"evidence_count": len(state.get("evidence", [])), "repository_sha": state["repository_sha"]}
    return {"result": result}

def proposal_node(state: AssistantState):
    context = "\n".join(str(item) for item in state.get("evidence", []))
    diff = draft_patch(state["task"], context, state["repository_sha"], state.get("correlation_id", "local"))
    proposal = PatchProposal(title="Proposed repository change", task=state["task"], diff=diff, base_sha=state["repository_sha"], files=[])
    validation = validate_diff_scope(diff, state["repository_sha"])
    return {"proposal": {**proposal.model_dump(), "validation": validation.model_dump()}}

def review_node(state: AssistantState):
    decision = interrupt({"kind": "patch_review", "proposal": state.get("proposal"), "message": "Review the proposed diff. Approval records a decision only; it does not apply or push code."})
    return {"review": decision}

def synthesize_node(state: AssistantState):
    if state["task_type"] == "patch":
        proposal = state.get("proposal", {})
        answer = "Patch proposal prepared for human review. No files were changed. " + ("The diff passed local scope validation." if proposal.get("validation", {}).get("valid") else "The diff is empty or failed validation; no patch can be applied.")
    else:
        evidence = {"tool_evidence": state.get("evidence", []), "inspection": state.get("result", {}), "repository_sha": state.get("repository_sha")}
        answer = synthesize_answer(state["task"], str(evidence), state.get("correlation_id", "local"))
    return {"answer": answer}

def route_after_retrieve(state: AssistantState):
    if state.get("result", {}).get("error"):
        return "inspect"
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

def run_task(task: str, thread_id: str, correlation_id: str | None = None, actor_role: str = "developer"):
    return workflow.invoke({"task": task, "correlation_id": correlation_id or thread_id, "actor_role": actor_role}, config={"configurable": {"thread_id": thread_id}})

def resume_review(thread_id: str, decision: dict):
    return workflow.invoke(Command(resume=decision), config={"configurable": {"thread_id": thread_id}})
