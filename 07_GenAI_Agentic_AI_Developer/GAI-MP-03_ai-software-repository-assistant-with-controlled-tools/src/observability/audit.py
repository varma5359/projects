import json
import logging
import os
from datetime import datetime, timezone
logger=logging.getLogger("blueoak.audit")
if not logger.handlers:
    handler=logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)
logger.setLevel(logging.INFO)

def record_event(event: str, correlation_id: str, details: dict):
    safe={key:value for key,value in details.items() if not any(word in key.lower() for word in ("secret","password","api_key","access_token","credential"))}
    logger.info(json.dumps({"event":event,"correlation_id":correlation_id,"timestamp":datetime.now(timezone.utc).isoformat(),"details":safe}))

def record_model_metrics(operation: str, correlation_id: str, response, latency_ms: float):
    usage=getattr(response,"usage_metadata",None) or getattr(response,"response_metadata",{}).get("token_usage",{})
    if not isinstance(usage,dict): usage={}
    input_tokens=usage.get("input_tokens",usage.get("prompt_tokens",0)) or 0
    output_tokens=usage.get("output_tokens",usage.get("completion_tokens",0)) or 0
    input_rate=os.getenv("MODEL_INPUT_COST_PER_1M")
    output_rate=os.getenv("MODEL_OUTPUT_COST_PER_1M")
    cost=None
    if input_rate is not None and output_rate is not None:
        cost=round(input_tokens*float(input_rate)/1_000_000+output_tokens*float(output_rate)/1_000_000,8)
    record_event("model_call_completed",correlation_id,{"operation":operation,"model":os.getenv("OPENAI_MODEL","gpt-4o-mini"),"prompt_version":"repository-assistant-v1","latency_ms":round(latency_ms,2),"input_tokens":input_tokens,"output_tokens":output_tokens,"estimated_cost_usd":cost})
