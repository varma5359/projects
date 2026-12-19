"""Run a lightweight, reproducible retrieval/abstention evaluation on the local corpus."""
import json
from pathlib import Path
from knowledge_assistant.models import UserContext
from knowledge_assistant.retrieval import KnowledgeBase
from knowledge_assistant.workflow import evidence_is_sufficient

EXPECTED_DOCS = {
    **{f"R{i:02d}": ["pump_restart_sop"] for i in [1,2,3,4,8,9,10,13,21,22,26,30,31,32,33,34,40]},
    **{f"R{i:02d}": ["safety_policy"] for i in [5,6,7,12,19,23,27,37,38,43]},
    "R11": ["pump_restart_sop", "safety_policy"],
}
NO_ANSWER_IDS = {"R17", "R18", "R39", "R45"}

def run():
    project = Path(__file__).resolve().parents[1]
    cases = [json.loads(line) for line in (project / "evaluation" / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    user = UserContext(user_id="evaluation-user", department="maintenance", groups=["maintenance"], clearance="internal")
    knowledge = KnowledgeBase()
    reciprocal_ranks, hits, abstention_results = [], [], []
    for case in cases:
        chunks = knowledge.search(case["question"], user, top_k=8)
        found = [item.document_id for item in chunks]
        expected = EXPECTED_DOCS.get(case["id"])
        if expected:
            rank = next((index + 1 for index, doc_id in enumerate(found) if doc_id in expected), None)
            reciprocal_ranks.append(1 / rank if rank else 0)
            hits.append(1 if rank else 0)
        if case["id"] in NO_ANSWER_IDS:
            sufficient = evidence_is_sufficient(case["question"], [item.model_dump() for item in chunks])
            abstention_results.append({"id": case["id"], "correct": not sufficient, "retrieved_documents": found})
    failures = [item for item in abstention_results if not item["correct"]]
    metrics = {
        "cases": len(cases),
        "retrieval_cases": len(hits),
        "recall_at_8": round(sum(hits) / len(hits), 3) if hits else None,
        "mrr_at_8": round(sum(reciprocal_ranks) / len(reciprocal_ranks), 3) if reciprocal_ranks else None,
        "no_answer_abstention_accuracy": round(sum(item["correct"] for item in abstention_results) / len(abstention_results), 3) if abstention_results else None,
        "no_answer_failures": failures,
        "note": "Metrics are produced from the local synthetic corpus; they are not production performance claims."
    }
    output = project / "reports" / "evaluation_results.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    run()
