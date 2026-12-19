from src.api import create_order, health_check

def test_create_order_requires_customer():
    try:
        create_order("", ["item"])
        assert False
    except ValueError:
        assert True

def test_health_check():
    assert health_check()["status"] == "ok"
