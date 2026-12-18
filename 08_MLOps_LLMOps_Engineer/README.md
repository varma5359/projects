# MLOps / LLMOps Engineer — Five Industry-Style Projects

This role contains **three dedicated MLOps projects and two dedicated LLMOps projects**. All five focus on operating, governing, releasing and monitoring machine-learning or LLM-based systems. None of these five is a model-development/ML-training curriculum project.

The briefs are designed to simulate the scope and engineering judgment commonly expected in a mid-level engineer's portfolio (approximately three years of practical exposure). They are not a substitute for three years of employment.

## Project map

| Order | ID | Project | Track | Main outcome |
|---:|---|---|---|---|
| 1 | MLOPS-MP-01 | Enterprise ML Lifecycle, Data/Model Versioning and Reproducible Training Platform | MLOps | DVC, MLflow, lineage, reproducibility, model registry lifecycle and approvals |
| 2 | MLOPS-MP-02 | Automated ML CI/CD, Model API Delivery and Safe Release Platform | MLOps | CI/CD, artifact validation, FastAPI, Docker, release gates, promotion and rollback |
| 3 | MLOPS-MP-03 | Production ML Monitoring, Drift Detection and Controlled Retraining Operations | MLOps | Data/model/service monitoring, drift, alerts, incidents, retraining governance |
| 4 | LLMOPS-MP-01 | Enterprise LLM Evaluation, Tracing and Observability Platform | LLMOps | RAG evaluation, groundedness, safety, traces, token cost, latency and release gates |
| 5 | LLMOPS-MP-02 | Production LLM Application Delivery, Guardrails and Cost/Reliability Operations | LLMOps | Provider abstraction, prompt/config versioning, tool governance, resilience, budgets and rollback |

## Track boundaries

### MLOps — projects 1 to 3

MLOps is responsible for the operational lifecycle of traditional ML models:
- dataset, code, environment and model artifact versioning;
- reproducible training pipelines and experiment lineage;
- model registry, approval and promotion;
- automated testing, CI/CD, packaging and inference delivery;
- service reliability, data/feature/model drift, delayed-label performance monitoring;
- incident management, controlled retraining, champion/challenger comparison and rollback.

### LLMOps — projects 4 to 5

LLMOps applies operational engineering to LLM-powered systems:
- evaluation datasets and versioned prompt/model/retrieval configurations;
- retrieval quality, answer grounding, citations, safety and regression evaluation;
- traces/spans across retrieval, prompt assembly, generation and tools;
- token usage, provider cost, latency, retries and quality trade-offs;
- prompt injection and untrusted-context handling;
- provider abstraction, rate limits, budgets, tool permissions, human approval and safe release/rollback.

### Not part of these five projects

Training new algorithms, basic data cleaning exercises and model experimentation belong to Data Science / Machine Learning Engineer projects. Here, a trained model or working LLM application is an input workload used to demonstrate operations. MLflow may appear in both ecosystems, but its purpose differs: model lifecycle lineage in MLOps; evaluation/run observability and release evidence in LLMOps.

## Recommended sequence

1. MLOPS-MP-01: establish reproducible data/model lineage and registry controls.
2. MLOPS-MP-02: package a pinned model into an API and automate delivery.
3. MLOPS-MP-03: monitor the service/model and govern incidents/retraining.
4. LLMOPS-MP-01: instrument and evaluate an existing RAG application.
5. LLMOPS-MP-02: operate an LLM application with guardrails, provider resilience and controlled releases.

The MLOps projects should share one model artifact and release history where practical. The LLMOps projects should share one RAG reference workload, evaluation set and release manifest. This demonstrates system continuity rather than five disconnected demos.

## Shared engineering standards

- Modular Python packages, explicit interfaces, type hints and structured logs.
- Versioned configuration and immutable release artifacts.
- Unit, contract, integration, security and failure-path tests.
- Reproducible local setup with pinned dependencies and documented commands.
- Secrets only through environment variables or approved secret stores.
- Synthetic or permitted public data; no private customer data or credentials.
- Failure injection and recovery demonstrations, not only happy-path screenshots.
- Separate proposed SLO/quality thresholds from measured results.
- Cloud/Kubernetes/paid observability services are optional unless the syllabus explicitly teaches them; local alternatives must support core acceptance.

## Evidence expected at approximately three-year level

For every project, the learner should be able to show:
- architecture and design trade-offs;
- a working implementation, not only notebooks or diagrams;
- contracts, configuration, logs, dashboards/reports and version history;
- automated tests and failure/incident simulations;
- release, rollback and operational runbooks;
- measured results with test conditions and limitations;
- a clear explanation of ownership boundaries and decisions.

A project brief alone is not professional experience. Build and verify each system before adding it to a resume. Describe the work honestly as an independently developed, industry-simulated portfolio project. Do not claim employment duration, real customers, production traffic, uptime, cost savings or incident history that did not occur.

## Data, safety and governance

- Use synthetic or public/permitted datasets and synthetic identities.
- Keep secrets and private data out of Git, logs, traces and artifacts.
- Apply least privilege and explicit approval to side-effecting tools.
- Treat LLM output and retrieved documents as untrusted inputs.
- Keep human approval for high-impact model/LLM releases and actions.
- Document limitations, retention, access, failure modes and rollback.

## Strong implementation standard — separate MLOps from LLMOps

These are advanced engineering simulations. A diagram or installed tool is not completion; candidates must demonstrate working pipelines, automated gates and operational evidence.

Traditional MLOps proof: versioned data/code, reproducible training, experiment lineage, dataset validation/leakage checks, model registry, CI quality gates, versioned serving API, monitoring for service/data/prediction drift, delayed-label evaluation, governed retraining, champion/challenger and rollback.

LLMOps proof: versioned prompts/model/provider/retrieval configuration, evaluation sets and release manifests; retrieval/groundedness/citation/safety/refusal evaluation; stage-level traces, token usage, estimated cost, latency, retries and feedback; prompt-injection tests, tool allowlists, server-side authorization, approval gates, privacy-aware logs; provider resilience, deadlines, budgets, circuit breakers and full release rollback.

Experience progression: 0–1 year reproduces a run, builds one CI workflow and serves a local model; 1–2 years adds versioning, quality gates, deployment, monitoring and rollback; 2–3 years demonstrates lifecycle lineage, safe promotion, drift/incident response or LLM evaluation/provider operations with fault-injection evidence.

Local-first tools are acceptable. Managed registries, Kubernetes, cloud monitoring and paid LLM APIs are optional. Use a deterministic mock provider for CI. Never fabricate uptime, cost savings or production usage.
