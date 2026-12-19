# Tool registry and permissions

| Tool | Purpose | Classification | Role | Limit | Side effect |
|---|---|---|---|---|---|
| index_repository | Index approved paths, language, symbols, docs and manifests | Read | developer | 1,000 entries | None |
| list_files | List approved text files | Read | developer | 500 paths | None |
| semantic_search_code | Retrieve relevant chunks from the local SQLite vector index | Read | developer | Top 20 | None |\n| search_code | Literal search with file/line evidence | Read | developer | 100 matches | None |
| read_file | Read bounded excerpt | Read | developer | 200 lines, size cap | None |
| inspect_dependencies | Read known manifests | Read | developer | Output cap | None |
| discover_tests | Find pytest files | Read | developer | 100 files | None |
| run_allowlisted_tests | Run pytest against discovered tests | Execute allowlist | developer after explicit request | timeout | Test process may create artifacts |
| propose_patch | Draft unified diff | Proposal | developer | Five files max | None |
| validate_patch | Check target scope and base SHA | Validation | reviewer | Five files max | None |

Every request is revalidated in the executor. MCP exposes read-only inspection only. No arbitrary shell, write, Git push or deployment tool is registered. The test runner uses a fixed executable and argument list with `shell=False`; it accepts only discovered test targets.
