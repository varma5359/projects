import json
import pytest
from src.models import InvoiceExtraction
from src.services.extraction import deterministic_extract, read_document
from src.services.repository import find_invoice


def test_text_document_reader_returns_page_and_evidence(tmp_path):
    path = tmp_path / "invoice.txt"
    path.write_text("Synthetic invoice body", encoding="utf-8")
    content, pages, evidence = read_document(path)
    assert content == "Synthetic invoice body"
    assert pages == 1
    assert evidence == {}


def test_deterministic_extraction_preserves_document_reference():
    payload = {
        "supplier_id": "SUP-1",
        "supplier_name": "Sample Supplier",
        "invoice_number": "INV-1",
        "invoice_date": "2026-12-01",
        "currency": "USD",
        "po_number": "PO-1",
        "line_items": [{
            "description": "Sample item",
            "item_code": "ITEM-1",
            "quantity": "1",
            "unit_price": "10",
            "tax_rate": "0",
            "line_total": "10",
        }],
        "subtotal": "10",
        "tax_total": "0",
        "total": "10",
        "confidence": 0.99,
    }
    invoice = deterministic_extract("invoice.txt", "INVOICE_JSON: " + json.dumps(payload))
    assert invoice.source_document == "invoice.txt"
    assert invoice.invoice_number == "INV-1"


def test_deterministic_extraction_rejects_missing_required_fields():
    with pytest.raises(ValueError):
        deterministic_extract("bad.txt", "INVOICE_JSON: {\"supplier_id\": \"SUP-1\"}")


def test_invoice_lookup_rejects_path_traversal():
    with pytest.raises(ValueError):
        find_invoice("../PROJECT_BRIEF.md")
