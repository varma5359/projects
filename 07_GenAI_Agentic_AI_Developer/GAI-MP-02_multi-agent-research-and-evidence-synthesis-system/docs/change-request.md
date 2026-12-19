# Change request CR-01 — Narrow source policy and freshness window

## Request
The research lead narrows the approved source list to `research.example.org` and `policy.example.org`, excludes all other domains, and requires publication dates from 2026-03-01 through 2026-06-30.

## Impact
- Planner scope and allowed-domain policy change.
- MCP search and open operations receive the updated allowlist and date window.
- Previously collected sources outside the new scope must not be reused.
- The reviewer should see the narrowed source set and any missing evidence.
- Re-run source coverage and the labelled evaluation after the policy change.

## Implementation procedure
Submit a new ResearchBrief with the new `allowed_domains`, `excluded_domains`, `date_from` and `date_to`. The MCP server applies these values to both search and open; it does not trust source recommendations from the model. The graph starts a fresh thread so evidence collected under the old scope is not silently carried forward.

## Acceptance
No source outside the two approved domains or date window appears in the new evidence ledger. If the narrowed scope cannot answer the question, the workflow produces a limitation or abstains rather than widening the search automatically.
