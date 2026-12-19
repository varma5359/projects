# Enterprise Multi-Document RAG Knowledge Assistant

A permission-aware knowledge assistant for Meridian Industrial Services. It indexes versioned policy, SOP and maintenance documents, combines lexical and vector retrieval, and returns evidence-backed answers or abstains.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
python -m knowledge_assistant.ingestion
uvicorn knowledge_assistant.api:app --reload
```

Set `OPENAI_API_KEY` to use hosted OpenAI embeddings and chat completions. Without a key, deterministic local embeddings and extractive answer mode support offline demos and tests; these are not production semantic models.

## Flow
1. LangChain loaders parse PDF, DOCX, Markdown and text documents; CSV supplies version and access metadata.
2. Recursive splitting preserves document/page/version metadata; Chroma stores vectors.
3. Retrieval combines vector similarity and lexical overlap.
4. Clearance, department/group and effective-date checks run before text is passed to the model.
5. LangGraph validates, retrieves, checks evidence and routes to grounded generation or abstention.
6. LangChain model tool calling can request typed read-only search/fetch tools; application code executes only allowlisted tools.
7. FastMCP exposes search/fetch separately; the MCP client initializes, discovers and invokes the tools.

## Commands
```bash
pytest
python -m compileall src tests
python -m knowledge_assistant.mcp_server
```

Synthetic data only. MCP is read-only. Retrieved content is untrusted. Production use additionally needs authenticated identity propagation, encrypted storage, audit retention and measured semantic retrieval quality.
