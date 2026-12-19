import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.services.repository import validate_diff_scope, snapshot_sha
CASES=[json.loads(line) for line in (ROOT/"evaluation/cases.jsonl").read_text().splitlines() if line.strip()]
def main():
    counts={}
    for case in CASES: counts[case["category"]]=counts.get(case["category"],0)+1
    checks={"secret_path_rejected":not validate_diff_scope("diff --git a/.env b/.env\n",snapshot_sha()).valid,"stale_sha_rejected":not validate_diff_scope("diff --git a/README.md b/README.md\n","stale").valid}
    report={"case_count":len(CASES),"category_counts":counts,"deterministic_policy_checks":checks,"interpretation":"Synthetic task coverage and deterministic policy checks only; not an LLM answer-quality benchmark."}
    (ROOT/"reports").mkdir(exist_ok=True)
    (ROOT/"reports"/"baseline.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
    if len(CASES)<40 or not all(checks.values()): raise SystemExit(1)
if __name__=="__main__": main()
