# Validation scope

The automated workflow checks installation, Python compilation, unit tests, repeatable Chroma indexing and the labelled retrieval/abstention evaluation.

The tests cover:
- document classification, group access and effective dates;
- supported corpus parsing and metadata preservation;
- deterministic offline embeddings and re-indexing without duplicate chunks;
- LangGraph cited extract, no-evidence abstention, unsupported exact-value abstention and invalid input routing;
- exact source-quote validation for citations.

The evaluation runner reports Recall@8, MRR@8 and no-answer abstention accuracy for the synthetic corpus. Hosted model quality, production identity integration, large-corpus retrieval quality and real enterprise MCP deployment are not claimed as tested by the offline CI workflow.
