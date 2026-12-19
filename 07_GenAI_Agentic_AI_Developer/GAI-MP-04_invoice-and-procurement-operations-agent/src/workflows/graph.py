import json
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command
from src.agents.model import explain_exceptions
from src.mcp_client.client import call_tool_sync
from src.models import InvoiceExtraction, MatchResult, Variance, PurchaseOrder, GoodsReceipt
from src.observability.audit import record_event
from src.services.cases import review_case
from src.services.extraction import extract_invoice
from src.services.repository import find_invoice


class ProcurementState(TypedDict, total=False):
    document_id: str
    actor_role: str
    correlation_id: str
    invoice: dict
    extraction_error: dict
    match: dict
    approval_case: dict
    explanation: str
    result: dict


def _tool_data(result):
    if getattr(result, "isError", False):
        message = " ".join(item.text for item in getattr(result, "content", []) if getattr(item, "text", None))
        raise ValueError(message or "Procurement MCP tool returned an error")
    data = getattr(result, "structuredContent", None)
    if data is not None:
        if isinstance(data, dict) and set(data) == {"result"}:
            return data["result"]
        return data
    for item in getattr(result, "content", []):
        if getattr(item, "text", None):
            value = json.loads(item.text)
            return value["result"] if isinstance(value, dict) and set(value) == {"result"} else value
    raise RuntimeError("MCP tool returned no structured result")


def _exception_match(invoice, code, message):
    return MatchResult(
        invoice_number=invoice.invoice_number,
        status="exception",
        duplicate=False,
        variances=[Variance(code=code, severity="high", message=message)],
        confidence=invoice.confidence,
        source_document=invoice.source_document,
    )


def extract_node(state):
    path = find_invoice(state["document_id"])
    try:
        invoice = extract_invoice(state["document_id"], path, state.get("correlation_id"))
    except Exception as exc:
        record_event("invoice_extraction_incomplete", state.get("correlation_id"), {
            "document_id": state["document_id"],
            "error_type": type(exc).__name__,
        })
        return {"extraction_error": {"reason": type(exc).__name__}}
    record_event("invoice_extracted", state.get("correlation_id"), {
        "document_id": state["document_id"],
        "confidence": invoice.confidence,
    })
    return {"invoice": invoice.model_dump(mode="json")}

def validate_node(state):
    if state.get("extraction_error"):
        return {}
    invoice = InvoiceExtraction.model_validate(state["invoice"])
    record_event("invoice_validated", state.get("correlation_id"), {
        "invoice_number": invoice.invoice_number,
        "source_document": invoice.source_document,
    })
    return {"invoice": invoice.model_dump(mode="json")}


def extraction_exception_node(state):
    error = state.get("extraction_error", {})
    case = _tool_data(call_tool_sync(
        "create_extraction_exception_case",
        {
            "document_id": state["document_id"],
            "reason": error.get("reason", "UnknownExtractionError"),
            "actor_role": state.get("actor_role", "ap"),
        },
    ))
    record_event("invoice_extraction_review_case_created", state.get("correlation_id"), {
        "case_id": case["case_id"],
        "document_id": state["document_id"],
    })
    return {
        "approval_case": case,
        "explanation": "Required invoice fields could not be validated. A reviewer must inspect the original document. Payable preparation is blocked until a valid invoice is extracted.",
    }


def route_after_validation(state):
    return "extraction_exception" if state.get("extraction_error") else "reconcile"


def reconcile_node(state):
    invoice = InvoiceExtraction.model_validate(state["invoice"])
    role = state.get("actor_role", "ap")
    try:
        supplier = _tool_data(call_tool_sync(
            "lookup_supplier_mcp",
            {"supplier_id": invoice.supplier_id, "actor_role": role},
        ))
        po = PurchaseOrder.model_validate(_tool_data(call_tool_sync(
            "fetch_purchase_order_mcp",
            {"po_number": invoice.po_number, "supplier_id": invoice.supplier_id, "actor_role": role},
        )))
        receipt = GoodsReceipt.model_validate(_tool_data(call_tool_sync(
            "fetch_goods_receipt_mcp",
            {"po_number": invoice.po_number, "supplier_id": invoice.supplier_id, "actor_role": role},
        )))
        variances = _tool_data(call_tool_sync(
            "calculate_invoice_variance_mcp",
            {
                "invoice": invoice.model_dump(mode="json"),
                "purchase_order": po.model_dump(mode="json"),
                "goods_receipt": receipt.model_dump(mode="json"),
                "supplier": supplier,
                "actor_role": role,
            },
        ))
        match = MatchResult(
            invoice_number=invoice.invoice_number,
            status="exception" if variances else "matched",
            duplicate=any(item.get("code") == "DUPLICATE_INVOICE" for item in variances),
            variances=[Variance.model_validate(item) for item in variances],
            confidence=invoice.confidence,
            source_document=invoice.source_document,
        )
    except ValueError as exc:
        message = str(exc).lower()
        if "purchase order not found" in message:
            match = _exception_match(invoice, "MISSING_PO", "Purchase order was not found for this supplier")
        elif "goods receipt not found" in message:
            match = _exception_match(invoice, "MISSING_GOODS_RECEIPT", "Goods receipt was not found for this purchase order")
        elif "supplier not found" in message:
            match = _exception_match(invoice, "SUPPLIER_NOT_FOUND", "Supplier master record was not found")
        else:
            match = _exception_match(invoice, "PROCUREMENT_LOOKUP_FAILED", "Procurement reference data could not be validated")
    except Exception as exc:
        record_event("procurement_lookup_failed", state.get("correlation_id"), {
            "error_type": type(exc).__name__,
        })
        match = _exception_match(invoice, "PROCUREMENT_LOOKUP_FAILED", "Procurement lookup or MCP validation failed; manual review is required")

    record_event("invoice_reconciled", state.get("correlation_id"), {
        "invoice_number": invoice.invoice_number,
        "variance_count": len(match.variances),
        "status": match.status,
    })
    return {"match": match.model_dump(mode="json")}


def exception_node(state):
    invoice = InvoiceExtraction.model_validate(state["invoice"])
    match = MatchResult.model_validate(state["match"])
    explanation = explain_exceptions(invoice, [item.model_dump(mode="json") for item in match.variances], state.get("correlation_id")) if match.variances else "Invoice matches the available PO and receipt. Reviewer approval is still required."
    case = _tool_data(call_tool_sync(
        "create_exception_case",
        {
            "invoice": invoice.model_dump(mode="json"),
            "match": match.model_dump(mode="json"),
            "actor_role": state.get("actor_role", "ap"),
        },
    ))
    record_event("invoice_review_case_created", state.get("correlation_id"), {
        "case_id": case["case_id"],
        "invoice_number": invoice.invoice_number,
        "variance_count": len(match.variances),
    })
    return {"explanation": explanation, "approval_case": case}


def review_node(state):
    decision = interrupt({
        "kind": "invoice_approval",
        "case": state["approval_case"],
        "explanation": state["explanation"],
        "message": "Reviewer decision required. Approval prepares a local payable draft only; no payment or supplier message is sent.",
    })
    return {
        "result": {
            "decision": decision["decision"],
            "reviewer_id": decision["reviewer_id"],
            "case_id": state["approval_case"]["case_id"],
        }
    }


def finalize_node(state):
    invoice_data = state.get("invoice")
    invoice = InvoiceExtraction.model_validate(invoice_data) if invoice_data else None
    review = state["result"]
    case = review_case(review["case_id"], review["reviewer_id"], review["decision"], invoice)
    record_event("invoice_review_finalized", state.get("correlation_id"), {
        "case_id": case.case_id,
        "decision": review["decision"],
        "status": case.status,
        "reviewer_id": review["reviewer_id"],
    })
    return {
        "result": {
            **review,
            "case": case.model_dump(mode="json"),
            "note": "No payment was initiated and no supplier communication was sent.",
        }
    }


def build_workflow():
    graph = StateGraph(ProcurementState)
    for name, node in [
        ("extract", extract_node),
        ("validate", validate_node),
        ("extraction_exception", extraction_exception_node),
        ("reconcile", reconcile_node),
        ("exception", exception_node),
        ("review", review_node),
        ("finalize", finalize_node),
    ]:
        graph.add_node(name, node)
    graph.add_edge(START, "extract")
    graph.add_edge("extract", "validate")
    graph.add_conditional_edges("validate", route_after_validation, {
        "reconcile": "reconcile",
        "extraction_exception": "extraction_exception",
    })
    graph.add_edge("extraction_exception", "review")
    graph.add_edge("reconcile", "exception")
    graph.add_edge("exception", "review")
    graph.add_edge("review", "finalize")
    graph.add_edge("finalize", END)
    return graph.compile(checkpointer=MemorySaver())


workflow = build_workflow()


def process_invoice(document_id, thread_id, actor_role="ap", correlation_id=None):
    if actor_role not in {"ap", "admin"}:
        raise PermissionError("Only AP or admin roles may submit invoices for processing")
    return workflow.invoke(
        {
            "document_id": document_id,
            "actor_role": actor_role,
            "correlation_id": correlation_id or thread_id,
        },
        config={"configurable": {"thread_id": thread_id}},
    )


def resume_invoice(thread_id, decision, reviewer_id, actor_role):
    if actor_role not in {"reviewer", "admin"}:
        raise PermissionError("Reviewer role required")
    if decision not in {"approve", "reject"}:
        raise ValueError("Invalid decision")
    if not reviewer_id.strip():
        raise ValueError("Reviewer identity is required")
    snapshot = workflow.get_state({"configurable": {"thread_id": thread_id}})
    if decision == "approve" and not snapshot.values.get("invoice"):
        raise ValueError("An invoice with validated fields is required before payable preparation")
    return workflow.invoke(
        Command(resume={"decision": decision, "reviewer_id": reviewer_id}),
        config={"configurable": {"thread_id": thread_id}},
    )
