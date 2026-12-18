# AI Engineer — Five Major Portfolio Projects

**Audience:** Freshers and candidates with 0–1 year of experience.  
**Suggested tools:** Python, PyTorch, NLP, computer vision, transformers, speech, embeddings, model APIs

These are independent portfolio assignments. Students build, validate and explain their own work.

## AIE-MP-01 — Intelligent Document Classification and Information Extraction

**Business problem:** Classify business documents and extract structured fields with confidence and validation.

**Build and submit:** Dataset curation, NLP/transformer baseline, extraction schema, evaluation, error analysis, API and human review. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report held-out precision/recall/F1 and field-level accuracy using licensed or synthetic documents. Quantify only results reproduced by the student.

## AIE-MP-02 — Computer Vision Manufacturing Quality Inspection

**Business problem:** Classify product images and flag visible defects in a simulated manufacturing inspection workflow.

**Build and submit:** Image dataset, augmentation, transfer learning, evaluation, confusion analysis and inference API. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show per-class metrics and false-negative analysis; document dataset licensing. Quantify only results reproduced by the student.

## AIE-MP-03 — Speech-to-Text Meeting Intelligence Assistant

**Business problem:** Transcribe permitted audio, summarize decisions and extract timestamped action items.

**Build and submit:** Speech recognition, optional diarization, summarization, structured validation, evaluation and privacy controls. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report word error rate on permitted data and evaluate timestamped summaries. Quantify only results reproduced by the student.

## AIE-MP-04 — Semantic Search and Personalized Recommendation Engine

**Business problem:** Combine semantic catalogue retrieval with user interaction signals to rank useful recommendations.

**Build and submit:** Embeddings, vector index, ranking, offline relevance metrics, API and explainable recommendation reasons. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report Recall@K/NDCG against a baseline; distinguish from document RAG. Quantify only results reproduced by the student.

## AIE-MP-05 — Multimodal Product Understanding Assistant

**Business problem:** Combine image and text inputs to answer product questions grounded in a structured catalogue.

**Build and submit:** Image/text ingestion, multimodal model/API, catalogue grounding, evaluation cases, safety checks and interface. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Evaluate image-grounded answers and error cases; document model limitations. Quantify only results reproduced by the student.


## Completion standard
A project is not resume-ready merely because a student followed a tutorial. The student must explain architecture, decisions, trade-offs, evaluation, failures and individual contribution.

## Trainer security
Do not store answer keys, completed reference solutions or confidential grading materials in this public repository. Keep Trainer Packs private with server-side authorization.

## Detailed project briefs

- [AIE-MP-01 — Intelligent Document Classification and Information Extraction](AIE-MP-01_intelligent-document-classification-and-information-extraction/PROJECT_BRIEF.md)
- [AIE-MP-02 — Computer Vision Manufacturing Quality Inspection](AIE-MP-02_computer-vision-manufacturing-quality-inspection/PROJECT_BRIEF.md)
- [AIE-MP-03 — Speech-to-Text Meeting Intelligence Assistant](AIE-MP-03_speech-to-text-meeting-intelligence-assistant/PROJECT_BRIEF.md)
- [AIE-MP-04 — Semantic Search and Personalized Recommendation Engine](AIE-MP-04_semantic-search-and-personalized-recommendation-engine/PROJECT_BRIEF.md)
- [AIE-MP-05 — Multimodal Product Understanding Assistant](AIE-MP-05_multimodal-product-understanding-assistant/PROJECT_BRIEF.md)

## Strong implementation standard — applied AI systems

AI Engineer projects must demonstrate an AI capability beyond a notebook or a thin API wrapper. Each solution should connect data preparation, model choice, evaluation, application integration and safe operation.

- Establish a measurable task definition and licensed/synthetic dataset with train/validation/test separation.
- Compare a simple baseline with a suitable pretrained, fine-tuned or classical model; justify the choice against compute, latency, quality and privacy constraints.
- Implement reusable preprocessing/inference modules, typed input/output contracts and model/provider adapters.
- Evaluate task-specific quality and failure slices; retain representative false positives, false negatives and uncertainty cases.
- Add confidence/abstention or human review when model output is uncertain or consequential.
- Build an application interface/API with input validation, batching/limits, timeouts, structured errors and privacy-aware logs.
- Test adversarial, malformed, out-of-distribution and degraded dependency scenarios.
- Include reproducible setup, model/data licenses, artifact provenance, measured latency/resource use and limitations.

Role boundary: AI Engineer integrates applied AI capabilities such as document AI, vision, speech, semantic retrieval and multimodal models into usable applications. ML Engineer focuses on predictive model engineering and algorithm/feature pipelines. GenAI / Agentic AI focuses on LLM-driven reasoning, tool use and agent workflows. Do not duplicate those roles.

Experience progression: 0–1 year delivers a bounded AI task with baseline and evaluation; 1–2 years adds robust inference, human review, deployment and error analysis; 2–3 years demonstrates optimization, model adaptation, multimodal/system integration, security and measured operational trade-offs.
