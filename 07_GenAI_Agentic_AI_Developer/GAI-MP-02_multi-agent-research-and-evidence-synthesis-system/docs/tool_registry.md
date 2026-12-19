# Tool registry

| Tool | Boundary | Access | Side effects | Validation |
|---|---|---|---|---|
| search_sources | MCP server | Source registry filtered by allowed/excluded domains and publication window | Read-only | Query, date range and max source count |
| open_source | MCP server | Re-checks domain/date policy before returning passage | Read-only | Source ID and active policy |
| extract_claims | MCP server | Extracts sentence claims from one opened source | Read-only | Requires source ID, URL, title and passage |
| compare_claims | MCP server | Checks exact quote support and potential opposing claims | Read-only | Claim IDs, quotes and source registry records |
| calculate_source_coverage | MCP server | Measures expected-topic coverage over collected passages | Read-only | Topic list and passage list |

The LangGraph researcher discovers MCP tools before invoking them. When an LLM key is configured, LangChain function calling selects a focused search query; the application adds the brief's source-policy constraints and the MCP server enforces them. Model output cannot expand the allowlist. No tool publishes a report or changes an external system.
