from src.services.vector_store import embed_text, index_chunks, search_vectors

def test_local_vector_store_indexes_and_retrieves_relevant_chunk(tmp_path):
    db=tmp_path/"vectors.sqlite3"
    chunks=[
        {"path":"billing.py","start_line":1,"content":"invoice payment reconciliation purchase order"},
        {"path":"weather.py","start_line":1,"content":"forecast temperature rainfall conditions"}
    ]
    assert index_chunks(chunks,"sha-1","/repo",db)==2
    results=search_vectors("invoice purchase order", "sha-1", "/repo", limit=1, db_path=db)
    assert results[0]["path"]=="billing.py"

def test_vector_store_rejects_empty_query(tmp_path):
    import pytest
    with pytest.raises(ValueError):
        search_vectors("", "sha-1", "/repo", db_path=tmp_path/"vectors.sqlite3")

def test_embedding_is_deterministic():
    assert embed_text("repository search") == embed_text("repository search")
