# Discovery and delivery scope

## Simulated stakeholders
- Research lead: defines the question, audience and decision context.
- Analyst: reviews sources, claims and report structure.
- Compliance reviewer: confirms source eligibility, freshness and evidence traceability.
- Report owner: approves or rejects the final draft.

## Discovery questions
1. What decision should the research support?
2. Which geography and publication window apply?
3. Which publishers/domains are allowed or excluded?
4. Which report sections and evidence depth are required?
5. What source count and research-round budget are acceptable?
6. Which claims require human verification before use?

## Assumptions
- The portfolio demo uses only the bundled synthetic source registry.
- Source publication dates and publishers are supplied by the registry, not inferred by the model.
- The brief's source policy is attached by application code and enforced by the MCP server.
- The human reviewer is represented by an explicit API decision; the demo does not implement enterprise SSO.

## In scope
- Research brief validation and planning.
- Domain/date-constrained source search and opening.
- Source provenance, claim extraction, exact-quote verification and simple contradiction flags.
- Topic coverage, bounded additional research, evidence-backed draft synthesis and human review/resume.
- Deterministic tests and a 30-case lexical retrieval baseline.

## Out of scope
- Unrestricted web crawling, paid data subscriptions, report auto-publication, investment/legal advice and production identity management.
- Treating model-generated claims as trusted observations.
- Autonomous financial or operational actions.

## Acceptance criteria
- Every extracted claim retains source ID, URL, publisher, publication date, access date and exact quote.
- Disallowed domains and out-of-window sources are rejected at both search and open.
- Unsupported quotes are rejected; potential contradictions are flagged.
- The workflow pauses before approval and resumes from the same thread checkpoint.
- Research rounds and source counts remain bounded.
- Tests and the evaluation runner can execute without a hosted model key.
