import json
import logging
from datetime import datetime, timezone
logger=logging.getLogger("blueoak.audit")
if not logger.handlers:
    handler=logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)
logger.setLevel(logging.INFO)
def record_event(event: str, correlation_id: str, details: dict):
    safe={key:value for key,value in details.items() if not any(word in key.lower() for word in ("secret","password","token","key"))}
    logger.info(json.dumps({"event":event,"correlation_id":correlation_id,"timestamp":datetime.now(timezone.utc).isoformat(),"details":safe}))
