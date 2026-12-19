from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(os.getenv("REPOSITORY_ROOT", ".")).expanduser().resolve()
EXCLUDED = {item.strip() for item in os.getenv("EXCLUDED_PATHS", ".git,.venv,venv,__pycache__,node_modules,dist,build").split(",") if item.strip()}
MAX_FILE_BYTES = int(os.getenv("MAX_FILE_BYTES", "200000"))
MAX_OUTPUT_CHARS = int(os.getenv("MAX_TOOL_OUTPUT_CHARS", "12000"))
TOOL_TIMEOUT = int(os.getenv("TOOL_TIMEOUT_SECONDS", "20"))
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
