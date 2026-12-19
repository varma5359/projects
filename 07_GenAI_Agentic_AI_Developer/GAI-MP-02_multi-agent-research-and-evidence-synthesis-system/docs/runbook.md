# Runbook

1. Install the project and copy .env.example to .env.
2. Start the API with `uvicorn src.api:app --reload`.
3. POST a ResearchBrief to /research.
4. Save the returned thread_id and inspect the evidence-backed draft in the review payload.
5. POST approve, reject or request_more to /research/{thread_id}/review.
6. Confirm the returned report status. Only approve yields approved.
7. Run `pytest` for deterministic checks.

For source-policy changes, update the brief's allowed_domains, excluded_domains and date window. The MCP server applies those values to both search and open. Re-run the evaluation after changing the source registry.
