# Retrieval evaluation

The 50-case JSONL dataset covers direct lookups, multi-document questions, version changes, access-control boundaries, adversarial prompts and no-answer cases.

Run after indexing the sample corpus:

```bash
python -m knowledge_assistant.ingestion
python evaluation/run_evaluation.py
```

The runner reports Recall@8 and MRR for cases with labelled relevant documents, plus abstention accuracy for the labelled no-answer subset. It writes a local `reports/evaluation_results.json` file. The result file is generated at runtime and is not a pre-filled performance claim.

The sample corpus is deliberately small and synthetic. These measurements are a reproducible learning baseline, not production retrieval quality evidence. Expand the corpus and add independently reviewed relevance labels before comparing embedding models or rerankers.
