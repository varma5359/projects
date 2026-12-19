import hashlib,sqlite3
from uuid import uuid4
from src.config import DB_PATH
from src.models import ApprovalCase,MatchResult,InvoiceExtraction
def initialize_db():
 DB_PATH.parent.mkdir(parents=True,exist_ok=True)
 with sqlite3.connect(DB_PATH) as db:
  db.execute("CREATE TABLE IF NOT EXISTS approval_cases(case_id TEXT PRIMARY KEY,invoice_number TEXT,supplier_id TEXT,status TEXT,idempotency_key TEXT UNIQUE,payload TEXT,reviewer_id TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
  db.execute("CREATE TABLE IF NOT EXISTS payable_drafts(idempotency_key TEXT PRIMARY KEY,case_id TEXT,invoice_number TEXT,supplier_id TEXT,total TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
def prepare_case(invoice,match):
 initialize_db();key=hashlib.sha256(f"{invoice.supplier_id}:{invoice.invoice_number}:{invoice.total}".encode()).hexdigest()
 with sqlite3.connect(DB_PATH) as db:
  row=db.execute("SELECT payload FROM approval_cases WHERE idempotency_key=?",(key,)).fetchone()
  if row:return ApprovalCase.model_validate_json(row[0])
  case=ApprovalCase(case_id=str(uuid4()),invoice_number=invoice.invoice_number,supplier_id=invoice.supplier_id,status="review_required",reasons=[v.message for v in match.variances] or ["Standard human approval required"],evidence={"invoice":invoice.model_dump(mode="json"),"match":match.model_dump(mode="json")},idempotency_key=key)
  db.execute("INSERT INTO approval_cases VALUES(?,?,?,?,?,?,NULL,CURRENT_TIMESTAMP)",(case.case_id,case.invoice_number,case.supplier_id,case.status,key,case.model_dump_json()))
  return case
def review_case(case_id,reviewer_id,decision,invoice):
 initialize_db()
 with sqlite3.connect(DB_PATH) as db:
  row=db.execute("SELECT payload FROM approval_cases WHERE case_id=?",(case_id,)).fetchone()
  if not row:raise ValueError("Approval case not found")
  case=ApprovalCase.model_validate_json(row[0])
  target="payable_prepared" if decision=="approve" else "rejected"
  if case.status!="review_required":
   if case.status==target:return case
   raise ValueError("Case already has a different terminal decision")
  if decision=="approve":
   db.execute("INSERT OR IGNORE INTO payable_drafts VALUES(?,?,?,?,?,CURRENT_TIMESTAMP)",(case.idempotency_key,case.case_id,case.invoice_number,case.supplier_id,str(invoice.total)))
   case.status="payable_prepared"
  else:case.status="rejected"
  db.execute("UPDATE approval_cases SET status=?,reviewer_id=?,payload=? WHERE case_id=?",(case.status,reviewer_id,case.model_dump_json(),case_id))
  return case
