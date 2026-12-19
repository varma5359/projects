import json
import logging
from datetime import datetime, timezone

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger("northstar.research")

def log_event(event: str, **fields):
    record={"event":event,"timestamp":datetime.now(timezone.utc).isoformat(),**fields}
    logger.info(json.dumps(record,default=str))
