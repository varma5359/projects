from src.tools.repository_tools import TOOLS
from src.workflows.graph import build_workflow
from src.agents.model import classify_task

def test_tool_registry_contains_expected_tools():
    names={tool.name for tool in TOOLS}
    assert {"list_files","search_code","read_file","inspect_dependencies","discover_tests","run_allowlisted_tests"} <= names

def test_workflow_compiles_with_explicit_graph():
    assert build_workflow() is not None

def test_offline_classifier_routes_search():
    assert classify_task("Find the API route").task_type=="search"

def test_offline_classifier_routes_patch():
    assert classify_task("Draft a patch for input validation").task_type=="patch"

def test_patch_workflow_pauses_for_review_and_resumes_without_writing(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    from src.workflows.graph import run_task, resume_review
    thread_id="project3-review-test"
    paused=run_task("Draft a patch for README documentation",thread_id)
    assert "__interrupt__" in paused
    resumed=resume_review(thread_id,{"decision":"reject"})
    assert resumed["review"]["decision"]=="reject"
    assert "No files were changed" in resumed["answer"]
