from decimal import Decimal
from src.models import InvoiceExtraction, PurchaseOrder, GoodsReceipt
from src.services.reconciliation import reconcile


def make_invoice(**updates):
    data = {
        "supplier_id": "SUP-100",
        "supplier_name": "Northwind",
        "invoice_number": "INV-TEST",
        "invoice_date": "2026-12-01",
        "currency": "USD",
        "po_number": "PO-7001",
        "line_items": [{
            "description": "Paper",
            "item_code": "PAPER-A4",
            "quantity": "10",
            "unit_price": "24",
            "tax_rate": "8.25",
            "line_total": "240",
        }],
        "subtotal": "240",
        "tax_total": "19.80",
        "total": "259.80",
        "source_document": "test.txt",
        "confidence": 0.99,
    }
    data.update(updates)
    return InvoiceExtraction.model_validate(data)


def fixtures(received="10"):
    po = PurchaseOrder.model_validate({
        "po_number": "PO-7001",
        "supplier_id": "SUP-100",
        "currency": "USD",
        "lines": [{
            "item_code": "PAPER-A4",
            "description": "Paper",
            "quantity": "10",
            "unit_price": "24",
            "tax_rate": "8.25",
        }],
    })
    receipt = GoodsReceipt.model_validate({
        "receipt_number": "GR-1",
        "po_number": "PO-7001",
        "supplier_id": "SUP-100",
        "lines": [{"item_code": "PAPER-A4", "received_quantity": received}],
    })
    return po, receipt


def test_clean_invoice_matches():
    po, receipt = fixtures()
    result = reconcile(make_invoice(), po, receipt)
    assert result.status == "matched"
    assert not result.variances


def test_price_and_over_receipt_are_flagged():
    po, receipt = fixtures("8")
    invoice = make_invoice(line_items=[{
        "description": "Paper",
        "item_code": "PAPER-A4",
        "quantity": "10",
        "unit_price": "26",
        "tax_rate": "8.25",
        "line_total": "260",
    }])
    codes = {item.code for item in reconcile(invoice, po, receipt).variances}
    assert {"PRICE_VARIANCE", "INVOICE_EXCEEDS_RECEIPT", "PARTIAL_RECEIPT"} <= codes


def test_currency_and_low_confidence_are_flagged():
    po, receipt = fixtures()
    codes = {item.code for item in reconcile(make_invoice(currency="EUR", confidence=0.4), po, receipt).variances}
    assert codes == {"CURRENCY_MISMATCH", "LOW_CONFIDENCE"}


def test_invoice_amount_components_are_checked():
    po, receipt = fixtures()
    invoice = make_invoice(
        line_items=[{
            "description": "Paper",
            "item_code": "PAPER-A4",
            "quantity": "10",
            "unit_price": "24",
            "tax_rate": "8.25",
            "line_total": "230",
        }],
        subtotal="230",
        tax_total="10",
        total="250",
    )
    codes = {item.code for item in reconcile(invoice, po, receipt).variances}
    assert {"LINE_TOTAL_MISMATCH", "SUBTOTAL_MISMATCH", "TAX_TOTAL_MISMATCH", "INVOICE_TOTAL_MISMATCH"} <= codes


def test_supplier_identity_and_status_are_checked():
    po, receipt = fixtures()
    supplier = {"supplier_id": "SUP-100", "name": "Different Supplier", "status": "inactive"}
    codes = {item.code for item in reconcile(make_invoice(), po, receipt, supplier=supplier).variances}
    assert {"SUPPLIER_NAME_MISMATCH", "INACTIVE_SUPPLIER"} <= codes


def test_receipt_reference_must_match_po():
    po, receipt = fixtures()
    receipt.po_number = "PO-OTHER"
    codes = {item.code for item in reconcile(make_invoice(), po, receipt).variances}
    assert "RECEIPT_REFERENCE_MISMATCH" in codes


def test_partial_invoice_is_flagged_without_overbilling():
    po, receipt = fixtures()
    invoice = make_invoice(line_items=[{
        "description": "Paper",
        "item_code": "PAPER-A4",
        "quantity": "8",
        "unit_price": "24",
        "tax_rate": "8.25",
        "line_total": "192",
    }], subtotal="192", tax_total="15.84", total="207.84")
    codes = {item.code for item in reconcile(invoice, po, receipt).variances}
    assert codes == {"PARTIAL_INVOICE"}
