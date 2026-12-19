def create_order(customer_id, items):
    if not customer_id or not items:
        raise ValueError("customer and items are required")
    return {"customer_id": customer_id, "items": items}

def health_check():
    return {"status": "ok"}
