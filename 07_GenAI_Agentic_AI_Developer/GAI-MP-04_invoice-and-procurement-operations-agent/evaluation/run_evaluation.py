import json,tempfile,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import src.services.repository as repository
from src.services.extraction import extract_invoice
from src.services.reconciliation import reconcile
from src.services.repository import find_invoice,fetch_purchase_order,fetch_goods_receipt
cases=[json.loads(line) for line in (ROOT/"evaluation/cases.jsonl").read_text().splitlines() if line.strip()]
def invoice_payload(case,index):
 price="11.00" if case["category"]=="price_variance" else "10.00"
 quantity="12" if case["category"]=="over_receipt" else "10"
 currency="EUR" if case["category"]=="currency_mismatch" else "USD"
 confidence=0.4 if case["category"]=="low_confidence" else 0.99
 return {"supplier_id":"SUP-TEST","supplier_name":"Synthetic Supplier","invoice_number":f"INV-{index:03d}","invoice_date":"2026-12-01","currency":currency,"po_number":"PO-TEST","line_items":[{"description":"Synthetic item","item_code":"ITEM-1","quantity":quantity,"unit_price":price,"tax_rate":"5.00","line_total":str(float(price)*int(quantity))}],"subtotal":str(float(price)*int(quantity)),"tax_total":"0","total":str(float(price)*int(quantity)),"source_page":1,"confidence":confidence,"evidence":{"invoice_number":f"fixture:{index}"}}
with tempfile.TemporaryDirectory() as temp:
 data=Path(temp);(data/"invoices").mkdir()
 (data/"suppliers.json").write_text(json.dumps([{"supplier_id":"SUP-TEST","name":"Synthetic Supplier"}]))
 (data/"purchase_orders.json").write_text(json.dumps([{"po_number":"PO-TEST","supplier_id":"SUP-TEST","currency":"USD","lines":[{"item_code":"ITEM-1","description":"Synthetic item","quantity":"10","unit_price":"10.00","tax_rate":"5.00"}]}]))
 (data/"goods_receipts.json").write_text(json.dumps([{"receipt_number":"GR-TEST","po_number":"PO-TEST","supplier_id":"SUP-TEST","lines":[{"item_code":"ITEM-1","received_quantity":"10"}]}]))
 (data/"processed_invoices.json").write_text("[]")
 repository.DATA_DIR=data
 results=[]
 for index,case in enumerate(cases,1):
  name=f"INV-{index:03d}.txt";payload=invoice_payload(case,index)
  (data/"invoices"/name).write_text("SYNTHETIC INVOICE\nINVOICE_JSON: "+json.dumps(payload))
  invoice=extract_invoice(name,find_invoice(name))
  po=fetch_purchase_order(invoice.po_number,invoice.supplier_id);receipt=fetch_goods_receipt(invoice.po_number,invoice.supplier_id)
  match=reconcile(invoice,po,receipt);actual=sorted(v.code for v in match.variances);expected=sorted(case["expected_variances"])
  results.append({"id":case["id"],"category":case["category"],"passed":actual==expected,"actual":actual,"expected":expected})
summary={"case_count":len(cases),"passed":sum(x["passed"] for x in results),"exception_recall":sum(x["passed"] for x in results)/len(results) if results else 0,"category_counts":{name:sum(x["category"]==name for x in results) for name in sorted({x["category"] for x in results})},"cases":results,"interpretation":"50 deterministic synthetic invoice fixtures test reconciliation categories. This does not measure OCR or live LLM field-extraction quality."}
out=ROOT/"reports"/"evaluation.json";out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(summary,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in summary.items() if k!="cases"},indent=2))
