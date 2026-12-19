import json
import logging
import os
import time
from uuid import uuid4

logger = logging.getLogger("cedarline.audit")
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)


def record_event(event, correlation_id=None, details=None):
    payload = {
        "event": event,
        "correlation_id": correlation_id or str(uuid4()),
        "timestamp": time.time(),
        "details": details or {},
    }
    logger.info(json.dumps(payload, default=str))


def record_model_usage(operation, response, elapsed_ms, correlation_id=None, model_name=None, prompt_version="v1"):
    usage = getattr(response, "usage_metadata", None) or {}
    if not usage:
        metadata = getattr(response, "response_metadata", None) or {}
        usage = metadata.get("token_usage", {}) or metadata.get("usage", {})
    input_tokens = usage.get("input_tokens", usage.get("prompt_tokens"))
    output_tokens = usage.get("output_tokens", usage.get("completion_tokens"))
    input_rate = float(os.getenv("OPENAI_INPUT_COST_PER_1M", "0"))
    output_rate = float(os.getenv("OPENAI_OUTPUT_COST_PER_1M", "0"))
    estimated_cost = None
    if input_tokens is not None and output_tokens is not None and (input_rate or output_rate):
        estimated_cost = (input_tokens * input_rate + output_tokens * output_rate) / 1_000_000
    record_event("model_call_completed", correlation_id, {
        "operation": operation,
        "model": model_name,
        "prompt_version": prompt_version,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "estimated_cost_usd": estimated_cost,
        "latency_ms": round(elapsed_ms, 2),
    })
