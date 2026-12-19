# Research evaluation

The 30-case JSONL dataset contains direct lookups, multi-source synthesis, exact values, excluded sources, freshness, adversarial and no-answer cases. It includes gold source IDs for answerable cases.

Run `python evaluation/run_evaluation.py` to calculate Recall@3 and MRR for the deterministic lexical source-registry baseline. Results are written to `reports/baseline.json`. The report explicitly labels this as a retrieval baseline, not an LLM answer-quality or production benchmark.

The workflow's unit/integration tests separately verify exact quote support, unsupported-claim rejection, simple contradiction detection, source policy and human approval/resume. Add independently reviewed claims and human-scored reports before reporting unsupported-claim rate, reviewer edit/rejection rate or model cost.
