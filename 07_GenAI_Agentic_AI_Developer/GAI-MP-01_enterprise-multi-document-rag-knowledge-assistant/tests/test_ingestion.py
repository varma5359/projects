from pathlib import Path
from knowledge_assistant.ingestion import LocalHashEmbeddings, build_index, load_documents

def test_local_embeddings_are_deterministic():
    embeddings = LocalHashEmbeddings()
    assert embeddings.embed_query("pump safety") == embeddings.embed_query("pump safety")
    assert len(embeddings.embed_query("pump safety")) == 128

def test_synthetic_corpus_loads_metadata():
    base = Path(__file__).parents[1]
    docs = load_documents(base / "data" / "corpus", base / "data" / "metadata.csv")
    assert len(docs) >= 2
    pump = next(doc for doc in docs if doc.metadata["document_id"] == "pump_restart_sop")
    assert pump.metadata["classification"] == "internal"
    assert pump.metadata["version"] == "2"

def test_reindex_does_not_duplicate_document_chunks(tmp_path):
    base = Path(__file__).parents[1]
    corpus, metadata, index = base / "data" / "corpus", base / "data" / "metadata.csv", tmp_path / "chroma"
    first = build_index(corpus, metadata, index)
    first_count = first._collection.count()
    second = build_index(corpus, metadata, index)
    assert second._collection.count() == first_count
