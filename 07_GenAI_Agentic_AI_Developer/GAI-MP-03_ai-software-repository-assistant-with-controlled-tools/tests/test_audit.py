import json
from src.observability.audit import record_event, record_model_metrics

def test_audit_redacts_credentials_but_keeps_usage(caplog):
    record_event("tool", "corr-1", {"api_key": "secret", "input_tokens": 12, "tool": "search_code"})
    line=caplog.records[-1].message
    data=json.loads(line)
    assert "api_key" not in data["details"]
    assert data["details"]["input_tokens"]==12

def test_model_metrics_capture_token_usage(caplog):
    class Response:
        usage_metadata={"input_tokens":10,"output_tokens":5}
    record_model_metrics("classify","corr-2",Response(),12.5)
    data=json.loads(caplog.records[-1].message)
    assert data["details"]["input_tokens"]==10
    assert data["details"]["latency_ms"]==12.5
