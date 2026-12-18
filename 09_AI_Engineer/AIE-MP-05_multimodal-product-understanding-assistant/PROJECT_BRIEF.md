# AIE-MP-05 — Multimodal Product Understanding Assistant

## AIE-MP-05 — Multimodal Product Understanding Assistant

**Business problem:** Combine image and text inputs to answer product questions grounded in a structured catalogue.

**Build and submit:** Image/text ingestion, multimodal model/API, catalogue grounding, evaluation cases, safety checks and interface. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Evaluate image-grounded answers and error cases; document model limitations. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
aie-mp-05/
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

## Implementation blueprint — grounded image-and-text product understanding

Create a licensed/synthetic product catalogue linking product IDs, images, attributes and verified descriptions. Build image and text ingestion with stable asset IDs; retrieve candidate catalogue records before answering. Use a multimodal model or image encoder plus text model, but constrain product facts to retrieved catalogue fields. Preserve image/product provenance and distinguish visible observations from verified catalogue facts. Abstain when image identity is ambiguous or evidence conflicts.

Implement validate_product_assets, encode_or_analyze_image, retrieve_catalogue_candidates, fuse_image_text_evidence, build_grounded_product_context, generate_structured_answer and validate_claim_support.

Evaluate product matching top-K, attribute extraction accuracy, grounded answer correctness and unsupported-claim rate on held-out products/images. Test visually similar variants, unseen products, low-quality images, misleading user text, missing catalogue entries, conflicting attributes and image prompt injection. Do not infer sensitive traits from images.

Evidence: catalogue manifest, model/system comparison, match metrics, attribute report, grounded/abstention examples, adversarial tests and measured inference cost/latency.

## Experience pathway (0–3 years)

### 0–1 years — grounded multimodal baseline
Prepare the existing image and text inputs, implement the specified image/text processing and produce the required structured product understanding output. Verify outputs against source attributes and clearly identify missing or uncertain evidence.

### 1–2 years — multimodal evaluation
Complete the documented ingestion, image/text representation, fusion or retrieval, response formatting and interface. Build a representative evaluation set; test missing images, mismatched product IDs, low-resolution images, conflicting text/image attributes and unsupported questions. Preserve source references for claims.

### 2–3 years — safe operational delivery
Within the same product-understanding scope, improve asset handling, traceability, privacy, latency, monitoring and fallback behaviour. Measure modality-specific errors and ensure uncertain attributes are flagged rather than fabricated. Do not expand into unrelated agent workflows.

**Technology tiers:** Core = the existing required multimodal model/runtime and data stack. Supporting = named evaluation, preprocessing and interface tools. Optional stretch = optional deployment/optimization components already in the brief.