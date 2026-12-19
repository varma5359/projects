import json
from pathlib import Path
from src.services.repository import find_invoice,fetch_purchase_order,fetch_goods_receipt
from src.services.extraction import extract_invoice
from src.services.reconciliation import reconcile
ROOT=Path(__file__).resolve().parents[1]
cases=[json.loads(x) for x in (ROOT/"evaluation/cases.jsonl").read_text().splitlines() if x.strip()]
results=[]
for case in cases:
 try:
  invoice=extract_invoice(case["document_id"],find_invoice(case["document_id"]))
  po=fetch_purchase_order(invoice.po_number,invoice.supplier_id);receipt=fetch_goods_receipt(invoice.po_number,invoice.supplier_id)
  match=reconcile(invoice,po,receipt);actual=sorted(v.code for v in match.variances)
  results.append({"id":case["id"],"passed":match.status==case["expected_status"] and actual==sorted(case["expected_variances"]),"actual":actual,"expected":case["expected_variances"]})
 except Exception as exc:
  results.append({"id":case["id"],"passed":case["expected_status"]=="exception" and case["expected_variances"]==["DOCUMENT_MISSING"],"actual":["DOCUMENT_MISSING"],"error":type(exc).__name__})
summary={"case_count":len(cases),"passed":sum(x["passed"] for x in results),"cases":results,"interpretation":"Small deterministic synthetic fixture baseline; not a representative OCR or LLM extraction benchmark."}
out=ROOT/"reports"/"evaluation.json";out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(summary,indent=2),encoding="utf-8")
print(json.dumps(summary,indent=2))
