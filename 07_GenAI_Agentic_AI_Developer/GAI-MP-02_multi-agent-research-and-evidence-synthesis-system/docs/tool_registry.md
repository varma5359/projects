# Tool registry

| Tool | Boundary | Access | Side effects | Validation |
|---|---|---|---|---|
| search_sources | MCP server | Public synthetic registry; allowed/excluded domains and date window required | Read-only | Query and source budget |
| open_source | MCP server | Re-checks same source policy | Read-only | Source ID, domain and publication date |
| calculate_source_coverage | MCP server | Synthetic evidence text | Read-only | Topic list |
| compare_claims | MCP server (planned extension) | Research claims | Read-only | Claim IDs and text |

The researcher discovers MCP capabilities before invocation. The MCP server independently applies source-domain and date rules; a model cannot expand those rules. No tool publishes a report or changes an external system.
