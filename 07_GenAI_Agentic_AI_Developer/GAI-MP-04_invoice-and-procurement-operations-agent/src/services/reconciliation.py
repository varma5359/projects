from decimal import Decimal
from src.config import PRICE_TOLERANCE_PERCENT, QUANTITY_TOLERANCE, TAX_TOLERANCE, CONFIDENCE_THRESHOLD
from src.models import MatchResult, Variance
from src.services.repository import load_json

CENT = Decimal("0.01")
ZERO = Decimal("0")


def detect_duplicate(invoice):
    return any(
        row["supplier_id"] == invoice.supplier_id
        and row["invoice_number"] == invoice.invoice_number
        and Decimal(str(row["total"])) == invoice.total
        and row["invoice_date"] == invoice.invoice_date.isoformat()
        for row in load_json("processed_invoices.json")
    )


def reconcile(invoice, po, receipt, supplier=None):
    issues = []

    def add(code, severity, message, invoice_value=None, reference_value=None):
        issues.append(Variance(
            code=code,
            severity=severity,
            message=message,
            invoice_value=invoice_value,
            reference_value=reference_value,
        ))

    if invoice.supplier_id != po.supplier_id or receipt.supplier_id != invoice.supplier_id:
        add("SUPPLIER_MISMATCH", "high", "Supplier does not match invoice, PO and goods receipt")
    if supplier:
        if supplier.get("supplier_id") != invoice.supplier_id:
            add("SUPPLIER_MISMATCH", "high", "Supplier master record does not match invoice")
        if supplier.get("status", "active").lower() != "active":
            add("INACTIVE_SUPPLIER", "high", "Supplier is not active")
        if supplier.get("name", "").strip().casefold() != invoice.supplier_name.strip().casefold():
            add("SUPPLIER_NAME_MISMATCH", "high", "Invoice supplier name differs from supplier master")
    if receipt.po_number != po.po_number or receipt.supplier_id != po.supplier_id:
        add("RECEIPT_REFERENCE_MISMATCH", "high", "Goods receipt does not belong to the selected purchase order")
    if invoice.po_number != po.po_number:
        add("PO_REFERENCE_MISMATCH", "high", "Invoice purchase-order reference does not match the selected PO")
    if invoice.currency != po.currency:
        add("CURRENCY_MISMATCH", "high", "Invoice and PO currencies differ")

    po_lines = {line.item_code: line for line in po.lines}
    receipt_lines = {line.item_code: line.received_quantity for line in receipt.lines}
    calculated_subtotal = ZERO
    calculated_tax = ZERO

    for line in invoice.line_items:
        line_amount = (line.quantity * line.unit_price).quantize(CENT)
        calculated_subtotal += line_amount
        calculated_tax += (line_amount * line.tax_rate / Decimal("100")).quantize(CENT)
        if abs(line.line_total - line_amount) > CENT:
            add("LINE_TOTAL_MISMATCH", "high", f"Line total does not equal quantity multiplied by unit price for {line.item_code or line.description}", str(line.line_total), str(line_amount))

        item_code = line.item_code or ""
        reference = po_lines.get(item_code)
        if reference is None:
            add("PO_LINE_MISSING", "high", f"Item {item_code or line.description} is absent from PO")
            continue

        if abs(line.unit_price - reference.unit_price) / max(reference.unit_price, CENT) * Decimal("100") > Decimal(str(PRICE_TOLERANCE_PERCENT)):
            add("PRICE_VARIANCE", "medium", f"Price variance for {item_code}", str(line.unit_price), str(reference.unit_price))
        if line.quantity > reference.quantity + Decimal(QUANTITY_TOLERANCE):
            add("INVOICE_EXCEEDS_PO", "high", f"Invoiced quantity exceeds PO quantity for {item_code}", str(line.quantity), str(reference.quantity))

        received = receipt_lines.get(item_code, ZERO)
        if line.quantity > received + Decimal(QUANTITY_TOLERANCE):
            add("INVOICE_EXCEEDS_RECEIPT", "high", f"Invoiced quantity exceeds received quantity for {item_code}", str(line.quantity), str(received))
        elif line.quantity < received:
            add("PARTIAL_INVOICE", "low", f"Invoice quantity is below received quantity for {item_code}", str(line.quantity), str(received))
        if received < reference.quantity:
            add("PARTIAL_RECEIPT", "medium", f"Goods receipt is below PO quantity for {item_code}", str(received), str(reference.quantity))
        if received > reference.quantity:
            add("RECEIPT_EXCEEDS_PO", "high", f"Received quantity exceeds PO quantity for {item_code}", str(received), str(reference.quantity))
        if abs(line.tax_rate - reference.tax_rate) > Decimal(str(TAX_TOLERANCE)):
            add("TAX_RATE_VARIANCE", "medium", f"Tax rate differs for {item_code}", str(line.tax_rate), str(reference.tax_rate))

    calculated_subtotal = calculated_subtotal.quantize(CENT)
    calculated_tax = calculated_tax.quantize(CENT)
    if abs(invoice.subtotal - calculated_subtotal) > CENT:
        add("SUBTOTAL_MISMATCH", "high", "Invoice subtotal does not equal the sum of line amounts", str(invoice.subtotal), str(calculated_subtotal))
    if abs(invoice.tax_total - calculated_tax) > CENT:
        add("TAX_TOTAL_MISMATCH", "high", "Invoice tax total does not equal calculated line tax", str(invoice.tax_total), str(calculated_tax))
    calculated_total = (invoice.subtotal + invoice.tax_total).quantize(CENT)
    if abs(invoice.total - calculated_total) > CENT:
        add("INVOICE_TOTAL_MISMATCH", "high", "Invoice total does not equal subtotal plus tax", str(invoice.total), str(calculated_total))

    if invoice.confidence < CONFIDENCE_THRESHOLD:
        add("LOW_CONFIDENCE", "high", "Extraction confidence is below the configured threshold", str(invoice.confidence), str(CONFIDENCE_THRESHOLD))

    duplicate = detect_duplicate(invoice)
    if duplicate:
        add("DUPLICATE_INVOICE", "high", "Duplicate supplier invoice detected")

    return MatchResult(
        invoice_number=invoice.invoice_number,
        status="exception" if issues else "matched",
        duplicate=duplicate,
        variances=issues,
        confidence=invoice.confidence,
        source_document=invoice.source_document,
    )
