import hashlib
import sqlite3
from uuid import uuid4
from src.config import DB_PATH
from src.models import ApprovalCase, MatchResult, InvoiceExtraction


def initialize_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS approval_cases(
                case_id TEXT PRIMARY KEY,
                invoice_number TEXT NOT NULL,
                supplier_id TEXT NOT NULL,
                status TEXT NOT NULL,
                idempotency_key TEXT UNIQUE NOT NULL,
                payload TEXT NOT NULL,
                reviewer_id TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS payable_drafts(
                idempotency_key TEXT PRIMARY KEY,
                case_id TEXT NOT NULL,
                invoice_number TEXT NOT NULL,
                supplier_id TEXT NOT NULL,
                total TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def prepare_case(invoice, match):
    initialize_db()
    identity = f"{invoice.supplier_id}:{invoice.invoice_number}:{invoice.invoice_date.isoformat()}:{invoice.currency}:{invoice.total}"
    key = hashlib.sha256(identity.encode("utf-8")).hexdigest()
    with sqlite3.connect(DB_PATH) as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute(
            "SELECT payload FROM approval_cases WHERE idempotency_key=?",
            (key,),
        ).fetchone()
        if row:
            return ApprovalCase.model_validate_json(row[0])

        case = ApprovalCase(
            case_id=str(uuid4()),
            invoice_number=invoice.invoice_number,
            supplier_id=invoice.supplier_id,
            status="review_required",
            reasons=[variance.message for variance in match.variances] or ["Standard human approval required"],
            evidence={
                "invoice": invoice.model_dump(mode="json"),
                "match": match.model_dump(mode="json"),
            },
            idempotency_key=key,
        )
        db.execute(
            "INSERT INTO approval_cases(case_id, invoice_number, supplier_id, status, idempotency_key, payload) VALUES(?,?,?,?,?,?)",
            (case.case_id, case.invoice_number, case.supplier_id, case.status, key, case.model_dump_json()),
        )
        return case


def prepare_extraction_case(document_id, reason):
    initialize_db()
    key = hashlib.sha256(f"extraction:{document_id}:{reason}".encode("utf-8")).hexdigest()
    with sqlite3.connect(DB_PATH) as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT payload FROM approval_cases WHERE idempotency_key=?", (key,)).fetchone()
        if row:
            return ApprovalCase.model_validate_json(row[0])
        case = ApprovalCase(
            case_id=str(uuid4()),
            invoice_number=None,
            supplier_id=None,
            status="review_required",
            reasons=["Invoice extraction is incomplete; manual document review is required"],
            evidence={"document_id": document_id, "extraction_error": reason},
            idempotency_key=key,
        )
        db.execute(
            "INSERT INTO approval_cases(case_id, invoice_number, supplier_id, status, idempotency_key, payload) VALUES(?,?,?,?,?,?)",
            (case.case_id, "", "", case.status, key, case.model_dump_json()),
        )
        return case


def review_case(case_id, reviewer_id, decision, invoice=None):
    if not reviewer_id or not reviewer_id.strip():
        raise ValueError("Reviewer identity is required")
    if decision not in {"approve", "reject"}:
        raise ValueError("Review decision must be approve or reject")

    initialize_db()
    with sqlite3.connect(DB_PATH, timeout=10) as db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute(
            "SELECT payload FROM approval_cases WHERE case_id=?",
            (case_id,),
        ).fetchone()
        if not row:
            raise ValueError("Approval case not found")

        case = ApprovalCase.model_validate_json(row[0])
        if invoice is None and decision == "approve":
            raise ValueError("An invoice with validated fields is required before payable preparation")
        if invoice is not None and (case.invoice_number != invoice.invoice_number or case.supplier_id != invoice.supplier_id):
            raise ValueError("Review invoice does not match the approval case")

        target = "payable_prepared" if decision == "approve" else "rejected"
        if case.status != "review_required":
            if case.status == target:
                return case
            raise ValueError("Case already has a different terminal decision")

        if decision == "approve":
            db.execute(
                "INSERT INTO payable_drafts(idempotency_key, case_id, invoice_number, supplier_id, total) VALUES(?,?,?,?,?)",
                (case.idempotency_key, case.case_id, case.invoice_number, case.supplier_id, str(invoice.total)),
            )
            case.status = "payable_prepared"
        else:
            case.status = "rejected"

        db.execute(
            "UPDATE approval_cases SET status=?, reviewer_id=?, payload=? WHERE case_id=?",
            (case.status, reviewer_id.strip(), case.model_dump_json(), case_id),
        )
        return case
