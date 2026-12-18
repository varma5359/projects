# LLMOPS-MP-02 — Production LLM Application Delivery, Guardrails and Cost/Reliability Operations

**Track:** Dedicated LLMOps  
**Level:** Advanced — three-year-experience simulation  
**Simulated organization:** BluePeak Enterprise Assist (fictional)  
**Project status:** Detailed assignment brief; implementation and operational evidence must be created independently.

## 1. Business scenario

BluePeak is preparing an internal enterprise assistant that uses an LLM, retrieval and approved business tools. The prototype works in a developer environment, but the organization needs controlled configuration, provider abstraction, secure secrets, policy enforcement, predictable latency/cost, safe tool execution and a reliable release process.

Build the operational platform around an LLM application: version prompts and model configuration, validate requests and outputs, enforce guardrails, control tools, handle provider failures, measure cost and support safe release/rollback.

The assistant itself is a reference workload. The primary outcome is production-minded LLM application operations—not simply a chat interface.

## 2. Reference application and trust boundaries

Use a RAG assistant with one or two low-risk mock tools (for example, search an approved knowledge base and create a draft support ticket). Tool actions must be simulated or require explicit human confirmation. Do not connect to real financial, HR, customer or destructive systems.

Define trust boundaries for:
- user input;
- retrieved documents (untrusted content);
- system/developer prompts;
- model output;
- tool arguments and tool results;
- secrets and provider credentials;
- logs, traces and feedback storage.

Treat retrieved content and model output as untrusted. Never allow a document or model response to override application policy.

## 3. Configuration and release management

- Create a provider abstraction so model/provider can be changed through validated configuration rather than code edits.
- Version system prompts, templates, model identifiers, generation parameters, retrieval settings, tool schemas and guardrail policies.
- Record a release manifest with code commit, dependency version, prompt hash, model/provider, corpus/index version and evaluation report.
- Separate development/test/release configuration.
- Support a deterministic mock provider for CI and local tests.
- Require evaluation and approval before promoting a prompt/model/configuration bundle.
- Roll back the complete compatible bundle, not only the model name.

## 4. Runtime architecture

Request gateway → authentication/authorization → input validation → policy checks → retrieval/context construction → model call → output validation/redaction → optional approved tool execution → response.

Cross-cutting services: provider adapter, prompt registry, configuration loader, bounded retry/timeout policy, token/cost meter, trace recorder, feedback endpoint and release manifest.

## 5. Guardrails and tool governance

Required controls:
- request size and content validation;
- prompt injection and untrusted retrieved-document handling;
- system prompt/secret exfiltration tests;
- output schema validation and unsupported-claim handling;
- refusal and fallback behavior;
- PII-like synthetic data redaction in logs;
- tool allowlist and per-tool argument schema;
- authorization check before every tool call;
- least-privilege mock tool identity;
- human confirmation for side effects;
- idempotency key for approved write-like mock actions;
- tool timeout, failure and retry policy.

Do not claim that prompt instructions alone provide security. Enforce policy in application code outside the model.

## 6. Reliability and capacity

- Set request deadlines and per-stage timeouts.
- Use bounded exponential backoff for retryable provider failures; do not retry non-retryable validation/policy errors.
- Add concurrency limits, queue/backpressure behavior and graceful overload responses.
- Define circuit-breaker behavior for sustained provider failure.
- Support fallback only to an explicitly approved compatible provider/model; log fallback reason and version.
- Track token input/output, estimated cost, latency, error rate, retries, rate-limit responses and tool outcomes.
- Add configurable per-request and per-user budget limits using synthetic identities.
- Test partial failures and cancellation; avoid duplicate tool side effects.

## 7. Required interfaces

| Function | Responsibility |
|---|---|
| `load_runtime_config(environment)` | Validate environment-specific provider/prompt/tool policy. |
| `resolve_release_manifest(release_id)` | Load pinned compatible runtime bundle. |
| `get_llm_provider(provider_config)` | Return provider adapter or deterministic mock. |
| `validate_user_request(request)` | Enforce request schema and limits. |
| `apply_input_guardrails(request, policy)` | Detect/reject unsafe or out-of-policy requests. |
| `retrieve_trusted_context(query, identity, config)` | Retrieve only authorized corpus content. |
| `validate_tool_call(tool_name, args, identity)` | Enforce allowlist, schema and authorization. |
| `require_human_approval(action)` | Gate side-effecting tool actions. |
| `validate_and_filter_output(response, policy)` | Validate output schema and apply required redaction/refusal. |
| `invoke_provider_with_policy(request, deadline)` | Apply timeout, bounded retry and circuit-breaker rules. |
| `record_usage_and_cost(trace, usage, pricing_version)` | Record token/cost metrics with assumptions. |
| `enforce_budget(identity, usage, budget)` | Enforce request/user budget policy. |
| `promote_llm_release(candidate, evaluation, approval)` | Promote only approved compatible release bundle. |
| `rollback_llm_release(previous_release, reason)` | Restore previous prompt/model/config bundle. |

## 8. Suggested repository structure

```text
llm_production_operations/
├── README.md
├── pyproject.toml
├── Dockerfile
├── compose.yaml
├── .env.example
├── configs/{dev,test,release}/
├── prompts/{versions}/
├── policies/{input,output,tools,budgets}/
├── app/{api,orchestration,providers,retrieval,tools}/
├── src/{guardrails,usage,telemetry,releases,resilience}/
├── mock_services/{knowledge_base,approved_tools}/
├── tests/{unit,contract,integration,security,chaos}/
├── .github/workflows/{ci.yml,release.yml}/
├── reports/{security,cost,latency,releases,incidents}/
└── docs/{architecture,threat-model,provider-policy,release-runbook,incident-runbook}.md
```

## 9. Technology

**Required:** Python, FastAPI or equivalent taught API framework, Pydantic, pytest, provider SDK abstraction, structured logging, configuration management, Git and Docker for local packaging.  
**Optional:** LangChain/LangGraph, LiteLLM, Redis/queue, OpenTelemetry, Langfuse, Kubernetes, cloud secret manager and managed gateways. Use a mock provider and local services so core acceptance does not depend on paid APIs.

## 10. Test, security and chaos scenarios

Test prompt injection in retrieved documents, unauthorized corpus access, secret exfiltration attempt, malformed tool arguments, unauthorized tool call, approval denial, repeated idempotency key, tool timeout, provider 429/5xx, provider timeout, circuit breaker open/close, fallback incompatibility, malformed model output, budget exceeded, missing usage metadata, cancellation and partial trace write.

Verify that policy denial cannot be overridden by model text; no side-effect tool executes without authorization and approval; retries do not duplicate actions; and secrets are not exposed in responses or logs.

## 11. Deliverables and acceptance

- [ ] Provider adapter and deterministic mock provider.
- [ ] Versioned prompt/config/model release manifest.
- [ ] Input/output guardrails and secure tool allowlist.
- [ ] Authorization and human approval for side effects.
- [ ] Timeout, retry, circuit-breaker, concurrency and fallback behavior.
- [ ] Token/cost budgets and latency/error telemetry.
- [ ] Security, contract, integration and chaos tests.
- [ ] Dockerized local runtime and CI/release workflow.
- [ ] Release/rollback evidence, threat model and incident runbooks.

**Acceptance:** The app can switch between configured providers without code changes; unsafe or unauthorized tool actions are blocked outside the model; provider failures are bounded; budgets and telemetry work; and a prompt/model/config bundle can be promoted or rolled back as one versioned release.

## 12. Change request simulation

The primary provider begins returning rate-limit errors and a new prompt version increases token usage. Demonstrate bounded retries, approved fallback behavior, per-user budget enforcement, cost/quality comparison, safe rollback and a post-incident report. Do not silently switch to an untested model.

## 13. Three-year-experience interview evidence

Explain provider abstraction, prompt/config versioning, trust boundaries, prompt injection, tool authorization, human approval, retries/circuit breakers, rate limits, budget controls, cost attribution and complete release rollback. Demonstrate actual fault-injection results and security tests.

**Portfolio integrity:** This project simulates advanced LLMOps responsibilities, not three years of employment. Do not fabricate real users, production traffic, uptime, token savings, provider contracts or incident history.

## Implementation blueprint — LLM application operations and incident response

Define a reference LLM/RAG service and release manifest containing code commit, prompt version/hash, provider/model, retrieval/index version, tool schema and evaluation report. Add provider adapters and deterministic mock; pin compatible fallback models. Enforce input/output policies, retrieval authorization, tool allowlists, typed arguments and server-side permission checks. Require approval for side effects. Add deadlines, per-stage timeouts, bounded retries, rate-limit handling, concurrency limits, circuit breaker and overload response. Track per-request/user token budgets, estimated cost, latency, retries, provider errors, fallback reason and tool outcomes. Promote and roll back the complete compatible runtime bundle. Create incident playbooks for provider outage, prompt regression, cost spike, unsafe output and tool failure.

Implement load_release_bundle, validate_runtime_policy, invoke_primary_provider, invoke_approved_fallback, enforce_request_budget, authorize_and_execute_tool, record_operational_trace, promote_release_bundle and rollback_release_bundle.

Inject provider 429/5xx/timeouts, incompatible fallback, circuit-breaker states, budget exhaustion, malicious retrieved content, unauthorized tool call, repeated write, approval denial, trace failure and rollback after prompt regression. Prove retries cannot duplicate side effects and policy denial cannot be overridden by prompt text.

Evidence: threat model, provider matrix, release history, cost/latency report, fault-injection transcript, incident timeline, approval/audit log, rollback proof and post-incident review. Separate mock/local results from real provider/production claims.

## Experience-level implementation pathway (0–3 years)

### 0–1 years — reproducible baseline operations
Reproduce the existing training, evaluation or LLM application workflow from documented inputs. Track code/configuration/data/model versions, run the stated checks and capture logs and outputs. Demonstrate one clean successful run and explain the artifact lineage.

### 1–2 years — automated validation and release workflow
Complete the specified pipeline, interfaces, release gates, tests, model/application packaging and deployment or monitoring stages. Test invalid data, failed jobs, dependency/configuration errors, health-check failures and rollback/recovery paths. Keep staging and production-like environments clearly separated where the brief defines them.

### 2–3 years — reliability, governance and incident readiness
Within the same service or lifecycle, improve access control, secrets management, observability, SLO/alert interpretation, capacity/cost visibility, incident runbooks, safe rollback, lineage and controlled retraining/re-evaluation. Demonstrate failure detection and recovery using evidence, not assumed production results.

### Technology tiers
- **Core:** the versioning, experiment tracking, CI/CD, serving, monitoring or LLMOps components explicitly required by this project.
- **Supporting:** existing testing, packaging, logging, reporting and documentation tools.
- **Optional stretch:** only tools identified as optional/advanced in the brief.
- Do not add Kubernetes, cloud infrastructure, model registries, orchestration engines or observability products as mandatory requirements unless the project already specifies them.