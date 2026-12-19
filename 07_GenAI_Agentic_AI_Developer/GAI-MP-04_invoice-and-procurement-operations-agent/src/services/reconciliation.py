from decimal import Decimal
from src.config import PRICE_TOLERANCE_PERCENT,QUANTITY_TOLERANCE,TAX_TOLERANCE,CONFIDENCE_THRESHOLD
from src.models import MatchResult,Variance
from src.services.repository import load_json
def detect_duplicate(invoice):
 return any(row["supplier_id"]==invoice.supplier_id and row["invoice_number"]==invoice.invoice_number and Decimal(str(row["total"]))==invoice.total and row["invoice_date"]==invoice.invoice_date.isoformat() for row in load_json("processed_invoices.json"))
def reconcile(invoice,po,receipt):
 issues=[]
 def add(code,severity,message,iv=None,rv=None):issues.append(Variance(code=code,severity=severity,message=message,invoice_value=iv,reference_value=rv))
 if invoice.supplier_id!=po.supplier_id or receipt.supplier_id!=invoice.supplier_id:add("SUPPLIER_MISMATCH","high","Supplier does not match PO and receipt")
 if invoice.currency!=po.currency:add("CURRENCY_MISMATCH","high","Invoice and PO currencies differ")
 po_lines={x.item_code:x for x in po.lines};received={x.item_code:x.received_quantity for x in receipt.lines}
 for line in invoice.line_items:
  ref=po_lines.get(line.item_code or "")
  if not ref:add("PO_LINE_MISSING","high",f"Item {line.item_code or line.description} is absent from PO");continue
  if abs(line.unit_price-ref.unit_price)/max(ref.unit_price,Decimal("0.01"))*100>Decimal(str(PRICE_TOLERANCE_PERCENT)):add("PRICE_VARIANCE","medium",f"Price variance for {line.item_code}",str(line.unit_price),str(ref.unit_price))
  got=received.get(line.item_code or "",Decimal("0"))
  if line.quantity>got+Decimal(QUANTITY_TOLERANCE):add("OVER_RECEIPT","high",f"Invoiced quantity exceeds received quantity for {line.item_code}",str(line.quantity),str(got))
  elif line.quantity<got:add("PARTIAL_INVOICE","low",f"Invoice quantity is below received quantity for {line.item_code}")
  if abs(line.tax_rate-ref.tax_rate)>Decimal(str(TAX_TOLERANCE)):add("TAX_RATE_VARIANCE","medium",f"Tax rate differs for {line.item_code}")
 if invoice.confidence<CONFIDENCE_THRESHOLD:add("LOW_CONFIDENCE","high","Extraction confidence below threshold")
 duplicate=detect_duplicate(invoice)
 if duplicate:add("DUPLICATE_INVOICE","high","Duplicate supplier invoice detected")
 return MatchResult(invoice_number=invoice.invoice_number,status="exception" if issues else "matched",duplicate=duplicate,variances=issues,confidence=invoice.confidence,source_document=invoice.source_document)
