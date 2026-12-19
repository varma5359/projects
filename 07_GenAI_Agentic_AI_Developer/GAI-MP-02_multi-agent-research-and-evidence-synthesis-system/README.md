# Multi-Agent Research and Evidence Synthesis System

A bounded research workflow for the fictional Northstar Market Intelligence team. It turns a scoped research brief into a source ledger, extracted claims, verification assessments and a draft report that cannot be published until a human reviewer approves it.

## Agent responsibilities
- **Planner:** validates the brief and proposes search questions, date limits and permitted domains.
- **Researcher:** discovers and opens only sources returned by the MCP source registry.
- **Evidence extractor:** converts source passages into traceable claims.
- **Verifier:** checks source support, duplicates and contradictions.
- **Synthesizer:** drafts paragraphs from verified claims only.
- **Human reviewer:** approves, rejects or requests one bounded evidence-gathering round.

## Stack and run

LangChain provides ChatOpenAI structured outputs and tool-call decisions. LangGraph owns the typed state, node transitions, bounded loop and review interrupt. MCP exposes the source registry independently; the MCP client discovers tools and invokes them. FastAPI exposes research and resume endpoints.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn src.api:app --reload
```

Start a research request with POST /research. It pauses at human review and returns a thread ID. Resume with POST /research/{thread_id}/review using approve, reject or request_more. The local synthetic source corpus is in data/sources.json. Set OPENAI_API_KEY for model-backed planning/synthesis; offline mode uses deterministic planning and extraction.

## Safety and limitations
The source MCP server is read-only and serves only the bundled synthetic registry. The source allowlist and date window are enforced by the tool server. A model suggestion is never treated as a source observation. Research is bounded by MAX_RESEARCH_ROUNDS. The in-memory checkpointer is for a single-process demo; production requires durable checkpoint storage and authenticated reviewer identity. No external web crawling or publication action is performed.
