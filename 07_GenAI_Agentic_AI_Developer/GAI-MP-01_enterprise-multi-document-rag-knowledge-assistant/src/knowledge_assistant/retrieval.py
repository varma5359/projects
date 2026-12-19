import os, re
from pathlib import Path
from langchain_chroma import Chroma
from knowledge_assistant.ingestion import get_embeddings
from knowledge_assistant.models import RetrievedChunk, UserContext
from knowledge_assistant.security import can_read

class KnowledgeBase:
    def __init__(self, persist_path: Path | None = None):
        path = persist_path or Path(os.getenv("CHROMA_PATH", "storage/chroma"))
        self.store = Chroma(collection_name="meridian_knowledge",
            persist_directory=str(path), embedding_function=get_embeddings())

    def search(self, query: str, user: UserContext, top_k: int = 8) -> list[RetrievedChunk]:
        # ACL checks happen before chunk text is returned to the model or caller.
        candidates = self.store.similarity_search_with_relevance_scores(query, k=max(top_k * 8, 40))
        query_terms = set(re.findall(r"[a-z0-9]+", query.lower()))
        ranked = []
        for document, vector_score in candidates:
            meta = document.metadata
            if not can_read(meta, user):
                continue
            terms = set(re.findall(r"[a-z0-9]+", document.page_content.lower()))
            lexical = len(query_terms & terms) / max(len(query_terms), 1)
            ranked.append((0.65 * float(vector_score) + 0.35 * lexical, document))
        ranked.sort(key=lambda item: item[0], reverse=True)
        output = []
        for score, document in ranked[:top_k]:
            meta = document.metadata
            output.append(RetrievedChunk(
                chunk_id=str(meta.get("chunk_id", "")), document_id=str(meta["document_id"]),
                title=str(meta.get("title", "")), version=str(meta.get("version", "1")),
                department=str(meta.get("department", "all")),
                classification=str(meta.get("classification", "public")),
                groups=meta.get("groups", []), page=meta.get("page"),
                section=meta.get("section") or None, text=document.page_content, score=score))
        return output

    def fetch_section(self, document_id: str, version: str, section_id: str, user: UserContext) -> dict:
        records = self.store.get(where={"document_id": document_id})
        for text, meta in zip(records.get("documents") or [], records.get("metadatas") or []):
            if str(meta.get("version", "1")) != version or not can_read(meta, user):
                continue
            if meta.get("chunk_id") == section_id:
                return {"document_id": document_id, "version": version, "text": text}
        raise LookupError("The requested section was not found or is not accessible.")

    def versions(self, document_id: str, user: UserContext) -> list[str]:
        records = self.store.get(where={"document_id": document_id})
        return sorted({str(meta.get("version", "1")) for meta in records.get("metadatas", [])
                       if can_read(meta, user)})
