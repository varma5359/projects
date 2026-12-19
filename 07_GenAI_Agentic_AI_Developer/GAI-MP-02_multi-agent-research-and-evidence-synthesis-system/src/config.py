import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
ROOT=Path(__file__).resolve().parents[1]
CORPUS=ROOT/os.getenv("SOURCE_CORPUS","data/sources.json")
MAX_ROUNDS=int(os.getenv("MAX_RESEARCH_ROUNDS","2"))
CHAT_MODEL=os.getenv("CHAT_MODEL","gpt-4o-mini")
