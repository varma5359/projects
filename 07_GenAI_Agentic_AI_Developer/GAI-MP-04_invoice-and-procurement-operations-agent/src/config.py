import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
ROOT=Path(__file__).resolve().parents[1]
DATA_DIR=Path(os.getenv("PROCUREMENT_DATA_DIR",str(ROOT/"data")))
DB_PATH=Path(os.getenv("PROCUREMENT_DB_PATH",str(ROOT/"reports"/"procurement_demo.sqlite3")))
CONFIDENCE_THRESHOLD=float(os.getenv("INVOICE_CONFIDENCE_THRESHOLD","0.85"))
PRICE_TOLERANCE_PERCENT=float(os.getenv("PRICE_TOLERANCE_PERCENT","2.0"))
QUANTITY_TOLERANCE=int(os.getenv("QUANTITY_TOLERANCE","0"))
TAX_TOLERANCE=float(os.getenv("TAX_TOLERANCE","0.50"))
MCP_TIMEOUT_SECONDS=int(os.getenv("MCP_TIMEOUT_SECONDS","15"))
OPENAI_MODEL=os.getenv("OPENAI_MODEL","gpt-4o-mini")
