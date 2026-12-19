import hashlib
import json
import math
import os
import re
import sqlite3
from pathlib import Path
from src.config import ROOT

TOKEN_PATTERN = re.compile(r"[A-Za-z_][A-Za-z0-9_]{1,}")

def embed_text(text: str, dimensions: int = 96) -> list[float]:
    """Create a deterministic, dependency-free feature-hash vector."""
    vector = [0.0] * dimensions
    for token in TOKEN_PATTERN.findall(text.lower()):
        digest = hashlib.sha256(token.encode("utf-8")).digest()
        slot = int.from_bytes(digest[:4], "big") % dimensions
        vector[slot] += 1.0 if digest[4] % 2 else -1.0
    norm = math.sqrt(sum(value * value for value in vector)) or 1.0
    return [value / norm for value in vector]

def _database_path(db_path: Path | None = None) -> Path:
    path = db_path or Path(os.getenv("VECTOR_STORE_PATH", str(Path.home() / ".blueoak_repository_assistant" / "vectors.sqlite3")) )
    path = path.expanduser().resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    return path

def index_chunks(chunks: list[dict], repository_sha: str, repository_path: str, db_path: Path | None = None) -> int:
    path = _database_path(db_path)
    with sqlite3.connect(path) as connection:
        connection.execute("""CREATE TABLE IF NOT EXISTS repository_chunks (
            repository_path TEXT NOT NULL, repository_sha TEXT NOT NULL,
            file_path TEXT NOT NULL, start_line INTEGER NOT NULL,
            content TEXT NOT NULL, vector TEXT NOT NULL)""")
        connection.execute("DELETE FROM repository_chunks WHERE repository_path = ?", (repository_path,))
        rows = [(repository_path, repository_sha, item["path"], item["start_line"], item["content"], json.dumps(embed_text(item["content"]))) for item in chunks]
        connection.executemany("INSERT INTO repository_chunks VALUES (?, ?, ?, ?, ?, ?)", rows)
    return len(chunks)

def search_vectors(query: str, repository_sha: str, repository_path: str, limit: int = 5, db_path: Path | None = None) -> list[dict]:
    if not query.strip() or limit < 1 or limit > 20:
        raise ValueError("Query must be non-empty and limit must be between 1 and 20")
    path = _database_path(db_path)
    if not path.exists():
        return []
    query_vector = embed_text(query)
    query_terms = set(TOKEN_PATTERN.findall(query.lower()))
    with sqlite3.connect(path) as connection:
        rows = connection.execute("SELECT file_path, start_line, content, vector FROM repository_chunks WHERE repository_path = ? AND repository_sha = ?", (repository_path, repository_sha)).fetchall()
    results = []
    for file_path, start_line, content, stored_vector in rows:
        vector = json.loads(stored_vector)
        cosine_score = sum(left * right for left, right in zip(query_vector, vector))
        content_terms = set(TOKEN_PATTERN.findall(content.lower()))
        lexical_score = len(query_terms & content_terms) / len(query_terms) if query_terms else 0.0
        score = 0.35 * cosine_score + 0.65 * lexical_score
        results.append({"path": file_path, "start_line": start_line, "content": content, "score": round(score, 4), "lexical_score": round(lexical_score, 4)})
    return sorted(results, key=lambda item: item["score"], reverse=True)[:limit]
