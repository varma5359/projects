# AIE-MP-04 — Semantic Search and Personalized Recommendation Engine

## AIE-MP-04 — Semantic Search and Personalized Recommendation Engine

**Business problem:** Combine semantic catalogue retrieval with user interaction signals to rank useful recommendations.

**Build and submit:** Embeddings, vector index, ranking, offline relevance metrics, API and explainable recommendation reasons. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report Recall@K/NDCG against a baseline; distinguish from document RAG. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
aie-mp-04/
├── README.md
├── docs/
│   ├── discovery-notes.md
│   ├── requirements.md
│   ├── architecture-or-process-design.md
│   ├── data-dictionary.md
│   ├── decision-log.md
│   ├── test-and-validation-report.md
│   ├── change-request.md
│   ├── deployment-and-runbook.md
│   └── final-handover.md
├── src/                 # role-appropriate implementation
├── data/                # synthetic/permitted data only
├── tests/               # tests or validation scripts
└── reports/             # outputs and evidence
```

Adapt the layout to the artifact; do not create empty folders. Model work should include dataset/model cards, leakage-safe evaluation, error analysis and reproducible inference. MLOps work should include versioned artifacts, CI/CD gates, monitoring, evaluation and operational evidence.

## Required delivery lifecycle

1. Discovery and stakeholder expectations.
2. Requirements baseline and traceability.
3. Architecture/data/model/service design and decision log.
4. Incremental end-to-end implementation.
5. Role-appropriate tests, evaluation, edge-case and security review.
6. Reproducible setup, observability/recovery notes and operational handover.
7. One controlled change request with impact analysis and regression evidence.
8. Stakeholder demo and interview explanation.

## Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.

## Implementation blueprint — semantic retrieval and explainable ranking

Define catalogue entities, searchable fields, user intent and relevance judgments. This project owns semantic search over catalogue content and a hybrid ranking layer; it is not a general-purpose RAG assistant and should not duplicate MLE-MP-03's interaction-model training. Build lexical and embedding retrieval baselines, compare hybrid fusion/reranking, and use only permitted interaction signals for personalization. Separate anonymous/default ranking from personalized ranking; provide privacy-safe opt-out.

Implement normalize_catalogue_item, build_embedding_index, retrieve_lexical_candidates, retrieve_semantic_candidates, fuse_candidate_scores, apply_personalization_context, rerank_results and explain_ranked_result.

Evaluate Recall@K, MRR/NDCG, latency, coverage and relevance slices using labelled queries. Test typo-heavy queries, synonyms, ambiguous terms, empty results, stale/deleted products, cold-start/no-history users, popularity bias and embedding/index version mismatch. Explanations must match actual ranking signals.

Evidence: catalogue schema, query set, lexical-vs-vector-vs-hybrid comparison, relevance metrics, latency profile, cold-start demo, privacy controls and explainability examples.

## Experience pathway (0–3 years)

### 0–1 years — baseline retrieval and ranking
Prepare the specified catalogue/content and query data, implement the existing semantic retrieval and ranking flow, and return explainable results. Define the item/user/query identifiers and evaluate a small representative set with explicit relevance judgments.

### 1–2 years — retrieval quality and personalization
Complete the documented indexing, embedding/search, filtering, ranking and user-context workflow. Evaluate retrieval and ranking separately, compare against a simple baseline, test cold-start and empty-result cases, and verify that personalization respects available user permissions and data.

### 2–3 years — operational quality
Improve index refresh/rebuild, latency, ranking diagnostics, access filtering, monitoring and reproducibility within the existing search/recommendation scope. Document bias, popularity effects, cold-start limitations and how relevance feedback is used. Do not introduce unrelated GenAI features.

**Technology tiers:** Core = existing search/index/model and application stack. Supporting = named data preparation, evaluation and API/UI tools. Optional stretch = only explicitly optional ranking or serving components.