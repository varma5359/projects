from src.billing import calculate_invoice_total

def test_invoice_total():
    assert calculate_invoice_total([{"quantity": 2, "unit_price": 5}]) == 10
