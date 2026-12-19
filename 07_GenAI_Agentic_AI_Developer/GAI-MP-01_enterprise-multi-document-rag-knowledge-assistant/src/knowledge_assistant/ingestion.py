import csv, hashlib, os
from pathlib import Path
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader, TextLoader
from langchain_core.embeddings import Embeddings
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

class LocalHashEmbeddings(Embeddings):
    """Deterministic offline adapter for tests/demos; not a semantic production model."""
    def __init__(self, dimensions: int = 128):
        self.dimensions = dimensions
    def _embed(self, text: str) -> list[float]:
        import math, re
        vector = [0.0] * self.dimensions
        for token in re.findall(r"[a-z0-9]+", text.lower()):
            digest = hashlib.sha256(token.encode()).digest()
            index = int.from_bytes(digest[:4], "big") % self.dimensions
            vector[index] += 1.0 if digest[4] % 2 else -1.0
        norm = math.sqrt(sum(value * value for value in vector)) or 1.0
        return [value / norm for value in vector]
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._embed(text) for text in texts]
    def embed_query(self, text: str) -> list[float]:
        return self._embed(text)

def get_embeddings() -> Embeddings:
    if os.getenv("OPENAI_API_KEY"):
        return OpenAIEmbeddings(model=os.getenv("EMBEDDING_MODEL", "text-embedding-3-small"))
    return LocalHashEmbeddings()

def read_metadata(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as file:
        return {row["document_id"]: row for row in csv.DictReader(file)}

def load_documents(corpus_path: Path, metadata_path: Path):
    from langchain_core.documents import Document
    metadata_by_id = read_metadata(metadata_path)
    documents = []
    for path in sorted(corpus_path.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".pdf", ".docx", ".md", ".txt"}:
            continue
        row = metadata_by_id.get(path.stem, {})
        if path.suffix.lower() == ".pdf":
            loaded = PyPDFLoader(str(path)).load()
        elif path.suffix.lower() == ".docx":
            loaded = Docx2txtLoader(str(path)).load()
        else:
            loaded = TextLoader(str(path), encoding="utf-8").load()
        for index, item in enumerate(loaded):
            meta = {
                "document_id": path.stem, "title": row.get("title") or path.stem,
                "department": row.get("department", "all"),
                "classification": row.get("classification", "public"),
                "version": row.get("version", "1"),
                "effective_from": row.get("effective_from", "2000-01-01"),
                "effective_to": row.get("effective_to") or "",
                "owner": row.get("owner", "Knowledge Team"),
                "groups": [x.strip() for x in row.get("groups", "").split(";") if x.strip()],
                "source_uri": row.get("source_uri", str(path)),
                "page": item.metadata.get("page", index + 1 if path.suffix.lower() == ".pdf" else None),
            }
            documents.append(Document(page_content=item.page_content, metadata=meta))
    return documents

def build_index(corpus_path: Path, metadata_path: Path, persist_path: Path):
    documents = load_documents(corpus_path, metadata_path)
    if not documents:
        raise ValueError(f"No supported documents found in {corpus_path}")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=int(os.getenv("CHUNK_SIZE", "700")),
        chunk_overlap=int(os.getenv("CHUNK_OVERLAP", "100")), add_start_index=True)
    chunks = splitter.split_documents(documents)
    for chunk in chunks:
        meta = chunk.metadata
        stable = f"{meta['document_id']}:{meta['version']}:{meta.get('page')}:{meta.get('start_index', 0)}"
        meta["chunk_id"] = hashlib.sha256(stable.encode()).hexdigest()
    persist_path.mkdir(parents=True, exist_ok=True)
    store = Chroma(collection_name="meridian_knowledge", persist_directory=str(persist_path),
                   embedding_function=get_embeddings())
    # Replace each indexed document on refresh so reruns do not duplicate stale chunks.
    for document_id in {doc.metadata["document_id"] for doc in documents}:
        existing = store.get(where={"document_id": document_id})
        if existing.get("ids"):
            store.delete(ids=existing["ids"])
    store.add_documents(chunks, ids=[doc.metadata["chunk_id"] for doc in chunks])
    return store

def main():
    store = build_index(Path(os.getenv("CORPUS_PATH", "data/corpus")),
                        Path(os.getenv("METADATA_PATH", "data/metadata.csv")),
                        Path(os.getenv("CHROMA_PATH", "storage/chroma")))
    print(f"Indexed {store._collection.count()} chunks.")

if __name__ == "__main__":
    main()
