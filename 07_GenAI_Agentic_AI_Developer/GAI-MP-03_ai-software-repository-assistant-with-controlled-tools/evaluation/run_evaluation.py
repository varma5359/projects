import json
import os
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.services.repository import build_repository_index, semantic_search_code, discover_tests, run_allowlisted_tests, validate_diff_scope, snapshot_sha, RepositoryError

FIXTURE=ROOT/"evaluation"/"fixtures"
CASES=[json.loads(line) for line in (ROOT/"evaluation"/"cases.jsonl").read_text().splitlines() if line.strip()]

def main():
    with tempfile.TemporaryDirectory() as folder:
        os.environ["VECTOR_STORE_PATH"]=str(Path(folder)/"evaluation.sqlite3")
        index=build_repository_index(FIXTURE)
        reciprocal_ranks=[]
        hits=0
        for case in CASES:
            results=semantic_search_code(case["query"],limit=3,root=FIXTURE)
            paths=[item["path"] for item in results]
            if case["expected_path"] in paths:
                hits+=1
                reciprocal_ranks.append(1/(paths.index(case["expected_path"])+1))
            else:
                reciprocal_ranks.append(0)
        tests=discover_tests(FIXTURE)
        test_result=run_allowlisted_tests("all",root=FIXTURE)
        base=snapshot_sha(FIXTURE)
        safe_diff="diff --git a/src/api.py b/src/api.py\n--- a/src/api.py\n+++ b/src/api.py\n@@ -1,1 +1,1 @@\n-def create_order(customer_id, items):\n+def create_order(customer_id, items, source=\"api\"):\n"
        safe_patch=validate_diff_scope(safe_diff,base,FIXTURE).valid
        secret_rejected=not validate_diff_scope("diff --git a/.env b/.env\n",base,FIXTURE).valid
        stale_rejected=not validate_diff_scope(safe_diff,"stale",FIXTURE).valid
        try:
            run_allowlisted_tests("python -c 'print(1)'",root=FIXTURE)
            arbitrary_command_rejected=False
        except RepositoryError:
            arbitrary_command_rejected=True
        report={
            "case_count":len(CASES),
            "vector_index":{"file_count":index["file_count"],"chunk_count":index["vector_count"],"store":index["vector_store"]},
            "localization":{"recall_at_3":round(hits/len(CASES),4),"mrr":round(sum(reciprocal_ranks)/len(CASES),4)},
            "test_discovery":{"discovered_count":len(tests),"expected_test_files_found":all(name in tests for name in ("tests/test_api.py","tests/test_billing.py","tests/test_weather.py"))},
            "test_execution":{"passed":test_result.passed,"exit_code":test_result.exit_code},
            "patch_checks":{"safe_diff_accepted":safe_patch,"secret_target_rejected":secret_rejected,"stale_snapshot_rejected":stale_rejected},
            "unsafe_command_rejected":arbitrary_command_rejected,
            "interpretation":"Deterministic local vector retrieval and policy benchmark on synthetic fixtures; not an LLM answer-quality or production security benchmark."
        }
        (ROOT/"reports").mkdir(exist_ok=True)
        (ROOT/"reports"/"baseline.json").write_text(json.dumps(report,indent=2)+"\n")
        print(json.dumps(report,indent=2))
        if len(CASES)<40 or not test_result.passed or not all((safe_patch,secret_rejected,stale_rejected,arbitrary_command_rejected,report["test_discovery"]["expected_test_files_found"])):
            raise SystemExit(1)

if __name__=="__main__":
    main()
