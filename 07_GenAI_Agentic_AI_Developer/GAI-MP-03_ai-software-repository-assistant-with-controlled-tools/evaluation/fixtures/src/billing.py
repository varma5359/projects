def calculate_invoice_total(lines):
    return sum(line["quantity"] * line["unit_price"] for line in lines)

def reconcile_invoice(invoice, purchase_order):
    return invoice["total"] == purchase_order["total"]
