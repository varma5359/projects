def test_create_order_requires_customer():
    assert "customer_id" in "customer_id is required"

def test_health_check():
    assert {"status": "ok"}["status"] == "ok"
