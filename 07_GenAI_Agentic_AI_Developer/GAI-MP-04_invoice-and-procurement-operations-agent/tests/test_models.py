import pytest
from pydantic import ValidationError
from src.models import InvoiceExtraction


def invoice_data():
    return {
        "supplier_id": "SUP-1",
        "supplier_name": "Sample Supplier",
        "invoice_number": "INV-1",
        "invoice_date": "2026-12-01",
        "currency": "usd",
        "po_number": "PO-1",
        "line_items": [{
            "description": "Sample item",
            "item_code": "ITEM-1",
            "quantity": "2",
            "unit_price": "10.00",
            "tax_rate": "5",
            "line_total": "20.00",
        }],
        "subtotal": "20.00",
        "tax_total": "1.00",
        "total": "21.00",
        "source_document": "invoice.txt",
        "confidence": 0.99,
    }


def test_currency_is_normalized_to_uppercase():
    invoice = InvoiceExtraction.model_validate(invoice_data())
    assert invoice.currency == "USD"


def test_invalid_currency_is_rejected():
    data = invoice_data()
    data["currency"] = "US dollars"
    with pytest.raises(ValidationError):
        InvoiceExtraction.model_validate(data)


def test_zero_or_negative_invoice_quantity_is_rejected():
    data = invoice_data()
    data["line_items"][0]["quantity"] = "0"
    with pytest.raises(ValidationError):
        InvoiceExtraction.model_validate(data)


def test_unexpected_invoice_fields_are_rejected():
    data = invoice_data()
    data["payment_account"] = "not-allowed"
    with pytest.raises(ValidationError):
        InvoiceExtraction.model_validate(data)
