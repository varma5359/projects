import json,logging,time
from uuid import uuid4
logger=logging.getLogger("cedarline.audit")
if not logger.handlers:
 handler=logging.StreamHandler();handler.setFormatter(logging.Formatter("%(message)s"));logger.addHandler(handler);logger.setLevel(logging.INFO)
def record_event(event,correlation_id=None,details=None):
 payload={"event":event,"correlation_id":correlation_id or str(uuid4()),"timestamp":time.time(),"details":details or {}}
 logger.info(json.dumps(payload,default=str))
