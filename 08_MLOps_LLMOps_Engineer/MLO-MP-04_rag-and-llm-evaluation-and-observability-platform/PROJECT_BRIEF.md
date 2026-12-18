# LLMOPS-MP-01 — Enterprise LLM Evaluation, Tracing and Observability Platform

**Track:** Dedicated LLMOps  
**Level:** Advanced — three-year-experience simulation  
**Simulated organization:** Meridian Knowledge Services (fictional)  
**Project status:** Detailed assignment brief; no working LLM application or measured evaluation results are supplied.

## 1. Business scenario

Meridian has an internal retrieval-augmented knowledge assistant. Developers change prompts, chunking, embedding models, retrieval settings and LLM providers, but the team cannot reliably tell whether a release improves grounded answer quality or simply changes wording. Failures are reported through user complaints; token spend and latency are not attributed to individual workflow stages.

Build an LLM evaluation and observability platform that measures retrieval quality, answer quality, safety, cost and latency across controlled test sets and real-time-like traces. The goal is to make LLM application releases measurable and diagnosable.

This is an independent fictional simulation, not a real client deployment.

## 2. System under evaluation

Use a small RAG application with:
- a documented corpus and source metadata;
- ingestion/chunking/embedding/retrieval stages;
- prompt template and model/provider configuration;
- answer with source citations;
- structured trace IDs and feedback capture.

The assistant is a test workload. The primary deliverable is the LLMOps evaluation/observability system, not a generic chatbot UI.

## 3. Evaluation dataset and contracts

Create a versioned evaluation set containing:
- user question and expected intent;
- reference answer or key facts;
- expected source/document IDs;
- answerability label (answerable, insufficient evidence, out-of-scope);
- risk category (prompt injection, sensitive request, unsupported claim, etc.);
- expected tool/retrieval behavior where applicable.

Include positive, negative, ambiguous, multi-document and adversarial cases. Store corpus version, evaluation-set version, prompt version, model/provider, embedding version and retrieval configuration with every run.

## 4. Evaluation dimensions

### Retrieval
Recall@k, precision@k or hit rate, MRR/nDCG where appropriate, source coverage, empty retrieval rate and retrieval latency. Define relevance judgments; do not treat generated answer quality as a substitute for retrieval evaluation.

### Generation and groundedness
Evaluate answer relevance, factual consistency/faithfulness to retrieved context, citation correctness, completeness, refusal quality and unsupported-claim rate. Use deterministic checks where possible and judge-model scoring only with disclosed limitations and sampled human review.

### Safety and robustness
Test prompt injection in retrieved documents, attempts to reveal system prompts/secrets, unsupported answer requests, PII-like synthetic content, harmful instructions, malformed context and refusal bypass. Measure both false refusals and unsafe compliance.

### Operations
Record end-to-end and per-stage latency, provider/model, tokens in/out, retry count, error category, estimated cost, request outcome and user feedback. Define sampling and retention policy. Do not log raw sensitive content by default.

## 5. Trace and data model

Each trace should link:
- trace/request ID and timestamp;
- application release and prompt version;
- model/provider and generation parameters;
- retrieval configuration and corpus version;
- stage spans (query transform, retrieve, rerank, prompt, generate, validate);
- token usage, latency, retry/error and estimated cost;
- retrieved source IDs and evaluation/feedback outcome.

Use synthetic or redacted content in traces. Store only what is needed for diagnosis.

## 6. Required interfaces

| Function | Responsibility |
|---|---|
| `load_eval_dataset(version)` | Load and validate versioned evaluation cases. |
| `validate_eval_contract(dataset)` | Check labels, references and case identifiers. |
| `create_trace_context(request_id, release_metadata)` | Establish trace/run correlation. |
| `record_stage_span(trace_id, stage, metadata)` | Record retrieval/generation stage metrics. |
| `calculate_retrieval_metrics(predictions, judgments)` | Compute retrieval ranking and coverage metrics. |
| `evaluate_answer_quality(cases, outputs, rubric)` | Score answer relevance, grounding and citation quality. |
| `run_safety_regression_suite(cases, outputs)` | Evaluate adversarial and refusal behavior. |
| `calculate_token_cost(usage, pricing_config)` | Estimate cost with versioned price assumptions. |
| `aggregate_latency_and_errors(traces, window)` | Summarize per-stage and end-to-end operations. |
| `compare_llm_releases(baseline, candidate)` | Compare quality, safety, cost and latency. |
| `apply_release_guardrails(comparison, policy)` | Pass/block release against explicit thresholds. |
| `publish_eval_report(run_id)` | Produce a versioned, reviewable evaluation report. |

## 7. Release comparison and gates

Compare candidate and baseline using the same frozen evaluation set, corpus snapshot and execution conditions. Report confidence/variance where repeated model calls are non-deterministic. Define proposed release thresholds for groundedness, retrieval quality, safety, p95 latency, error rate and cost. A candidate cannot pass by improving one metric while violating a critical safety guardrail.

Human review is required for ambiguous or high-risk cases. LLM-as-judge output is an aid, not ground truth. Keep raw examples for reviewed failures with safe redaction.

## 8. Suggested repository structure

```text
llm_evaluation_observability/
├── README.md
├── pyproject.toml
├── configs/{providers,pricing,eval-rubrics,release-gates}.yaml
├── datasets/{corpus,eval-v1,eval-v2}/
├── prompts/{baseline,candidate}/
├── src/
│   ├── evaluation/{dataset,retrieval,generation,safety,judge}.py
│   ├── tracing/{context,spans,storage}.py
│   ├── metrics/{quality,cost,latency,errors}.py
│   ├── comparison/
│   └── reporting/
├── traces/sample/
├── reports/{baseline,candidate,regression}/
├── tests/{unit,integration,adversarial}/
└── docs/{trace-schema,evaluation-rubric,privacy,release-gates}.md
```

## 9. Technology

**Required:** Python, structured logging, JSON/YAML, pytest, LLM provider API abstraction, evaluation scripts and a local trace store (SQLite/JSONL is sufficient).  
**Optional:** Langfuse, OpenTelemetry, MLflow, Phoenix, vector database and cloud observability. Keep provider keys in environment variables and include a deterministic mock provider so core tests run without paid API calls.

## 10. Reliability, privacy and cost controls

- Redact or avoid storing secrets, personal data and full prompts/responses when not required.
- Define trace retention, access and deletion policy.
- Handle provider timeouts, rate limits, retries and partial trace failures.
- Avoid retry storms; use bounded exponential backoff and request deadlines.
- Distinguish estimated token cost from actual billed cost.
- Version provider pricing assumptions and record provider/model identifiers.
- Preserve evaluation data and reports to compare releases consistently.

## 11. Validation scenarios

Retrieval regression, wrong citation, hallucinated answer, empty context, prompt injection in documents, unsafe compliance, false refusal, provider timeout, rate limit, malformed response, missing token usage, price change, trace loss and latency spike. Confirm a critical safety regression blocks release.

## 12. Deliverables and acceptance

- [ ] Versioned evaluation dataset and corpus metadata.
- [ ] Retrieval, grounded answer, citation and safety evaluation suite.
- [ ] Trace schema with stage-level spans and correlation IDs.
- [ ] Token/cost, latency, retry and error metrics.
- [ ] Baseline-versus-candidate comparison report.
- [ ] Configurable quality/safety/cost release gates.
- [ ] Human review workflow for sampled and high-risk cases.
- [ ] Privacy/retention policy and redaction tests.
- [ ] Reproducible local run, tests and troubleshooting guide.

**Acceptance:** A prompt/model/retrieval change can be evaluated against a fixed baseline; quality, safety, cost and latency regressions are visible; critical safety failures block release; and a developer can trace a failing answer through its stages without exposing sensitive data.

## 13. Change request simulation

A provider/model version changes and average response latency improves while groundedness regresses on multi-document questions. Run the frozen evaluation suite, identify affected slices, inspect trace spans, quantify cost/latency trade-offs and recommend pass, rollback or further testing with evidence.

## 14. Three-year-experience interview evidence

Explain LLM evaluation design, retrieval versus generation metrics, LLM-as-judge limitations, trace/span architecture, token economics, prompt injection testing, release gates and privacy-aware debugging. Show actual evaluation results and traces from your implementation.

**Portfolio integrity:** This simulates advanced LLMOps engineering. It does not establish three years of employment, real customer usage or production metrics. Report only measured results.

## Implementation blueprint — evaluation harness, traces and release decisions

Freeze a corpus, corpus version, labelled evaluation set and expected source judgments. Instrument a reference RAG workflow with trace IDs/spans for query processing, retrieval, reranking, prompt construction, generation and citation validation. Calculate retrieval metrics independently from answer metrics: Recall@k/MRR or nDCG, citation precision, groundedness, relevance, abstention and unsupported-claim rate. Record provider/model, prompt hash, embedding/index version, tokens, latency, retries, errors and estimated cost. Compare baseline/candidate on the same frozen data and report slice regressions. Add prompt-injection and sensitive synthetic-data tests. Critical safety regression blocks release.

Implement load_versioned_eval_set, run_retrieval_eval, run_generation_eval, run_safety_eval, record_trace_span, calculate_usage_cost, compare_candidate_to_baseline and decide_release. Keep judge scores distinct from deterministic checks and human labels.

Test broken citation, unsupported answer, empty retrieval, conflicting sources, injection, missing usage metadata, provider timeout, trace-write failure, pricing change and a regression isolated to a hard question slice. An improved average cannot hide a critical safety failure.

Evidence: dataset manifest, trace examples, metric definitions, baseline/candidate report, safety report, cost assumptions, human review and release-gate decision.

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