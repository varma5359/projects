from src.mcp_server import permitted

def test_excluded_domain_is_never_permitted():
    assert not permitted({"url":"https://blocked.example.net/story","publication_date":"2026-02-01"},
        [],["example.net"],"2026-01-01","2026-12-31")

def test_out_of_window_source_is_rejected():
    assert not permitted({"url":"https://research.example.org/story","publication_date":"2024-01-01"},
        [],[],"2026-01-01","2026-12-31")

def test_allowed_domain_and_date_pass():
    assert permitted({"url":"https://research.example.org/story","publication_date":"2026-02-01"},
        ["example.org"],[],"2026-01-01","2026-12-31")
