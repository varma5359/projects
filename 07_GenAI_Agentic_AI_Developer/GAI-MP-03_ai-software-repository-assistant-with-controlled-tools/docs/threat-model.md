# Threat model

| Threat | Control | Verification |
|---|---|---|
| Prompt injection in README/comments | Retrieved text is untrusted evidence; fixed system policy; no secret or shell tool | Adversarial-content test scenario |
| Path traversal | Resolve path and require it under repository root | traversal test |
| Secret leakage | Deny secret-like names and configured excluded paths | secret read test |
| Arbitrary command execution | No shell tool; fixed pytest invocation with validated target and shell disabled | unsupported target test |
| Excessive permissions | MCP read-only; patch is proposal only; application disabled | tool registry and review tests |
| Symlink escape | Do not follow directory symlinks; reject file symlink | symlink test |
| Unsafe retries | One bounded call; no automatic retries | workflow state and timeout |
| Stale proposal | Compare base repository SHA before validation | stale SHA test |
| Oversized output | File, line, match and response caps | size boundary tests |
| Secret in logs | Log summaries and redact key-like field names | audit test |

Residual risk: local test code can have side effects; this is not a sandbox. Use only trusted disposable checkouts. Production needs OS/container isolation, authenticated roles, durable audit storage and independent security review.
