# Research evaluation

The 30-case JSONL dataset includes direct lookups, multi-source synthesis, exact values, excluded sources, freshness, adversarial and no-answer cases. Answerable cases include gold source IDs and expected sentence-level claim IDs.

Run `python evaluation/run_evaluation.py` to calculate Recall@3 and MRR for the deterministic lexical source-registry baseline. The evaluator excludes the intentionally blocked domain and writes results to `reports/baseline.json`. This is a retrieval baseline only, not an LLM answer-quality or production benchmark.

The workflow tests separately cover exact quote support, unsupported-claim rejection, opposing-claim detection, source policy and human approval/resume. A future expanded evaluation should add independently reviewed gold claims and human-scored reports to measure unsupported-claim rate, citation validity, reviewer edits/rejections and cost per brief.
