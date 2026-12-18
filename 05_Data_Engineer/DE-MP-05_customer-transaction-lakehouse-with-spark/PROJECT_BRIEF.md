# DE-MP-05 — Customer Transaction Lakehouse with Spark

**Simulated client:** CedarWave Financial Services (fictional) | **Sponsor:** Data & Risk Director | **Technical owner:** Lakehouse Platform Engineer

## Business problem
CedarWave receives transaction, account, customer and merchant data from multiple sources. Schemas evolve, duplicates occur and analysts cannot reproduce historical results. Build a Spark lakehouse with bronze, silver and gold layers, incremental processing, schema evolution controls and performance comparisons.

**In scope:** Spark batch processing, layered storage, schema enforcement/evolution, deduplication, incremental merge, partition design, quality checks, lineage and performance evidence. **Out of scope:** real financial data, payment execution, credit decisions, production cloud deployment and regulated reporting certification.

## Source contracts and grain
Use synthetic or permitted public data.

| Dataset | Grain | Minimum fields |
|---|---|---|
| transactions | One row per transaction event | transaction_id, account_id, merchant_id, event_type, amount, currency, event_ts, source_updated_at |
| accounts | One row per account version | account_id, customer_id, account_type, status, opened_at, updated_at |
| customers | One row per customer version | customer_id, region_code, segment, created_at, updated_at |
| merchants | One row per merchant version | merchant_id, category, country_code, active_flag, updated_at |

Document key uniqueness, decimal precision, timezone, event types, sign convention for reversals/refunds and schema version. Test duplicate IDs, late updates, missing keys, unsupported currencies and new optional columns.

## Lakehouse layers
**Bronze:** preserve original files/events, ingestion timestamp, source, batch ID, checksum and schema version. Never overwrite raw data during reprocessing.

**Silver:** enforce typed schemas and normalized timestamps/currencies; deduplicate with documented business keys and deterministic tie-breaking (e.g. latest source_updated_at); quarantine invalid rows with reasons; resolve late dimensions and preserve bronze lineage.

**Gold:** publish transaction fact at one row per accepted event, daily account activity and merchant/category aggregates. Define inflow, outflow, reversal and net movement separately; do not treat every event as positive revenue. Include freshness and quality metadata.

## Spark implementation requirements
Use PySpark DataFrame APIs and explicit schemas. Avoid collecting large datasets to the driver or Python row loops for distributed transformations. Choose partitions based on query patterns/cardinality; avoid partition explosion. Explain small-file handling and repartition/coalesce choices.

Implement incremental processing with a stable watermark/change sequence. Use Delta Lake or another transactional format only if taught/available; otherwise provide a documented local Parquet alternative and state its limitations. Schema evolution follows policy, not blind auto-merge.

Suggested functions: read_bronze_batch, validate_source_schema, standardize_transactions, deduplicate_transactions, quarantine_invalid_records, merge_silver_incremental, build_gold_aggregates, reconcile_layer_counts and benchmark_spark_job.

## Repository structure
- config/: schemas, paths and partition rules
- schemas/: explicit source and canonical schemas
- src/bronze, src/silver, src/gold, src/quality, src/incremental and src/benchmarks
- data/sample, data/raw and data/quarantine
- sql/: gold queries and validation
- tests/unit, tests/integration and tests/fixtures
- reports/quality, reports/benchmark and reports/reconciliation
- docs/: architecture, data dictionary, decisions and runbook

## Scale, performance and reliability
Create at least two reproducible dataset sizes. Record row count, file count, input size, partition count, Spark configuration, machine/runtime and elapsed time. Compare baseline and improved transformations and explain trade-offs. Do not claim speedups without repeatable measurements.

Write to run-scoped staging and promote only after quality/reconciliation checks. Make output deterministic for the same input snapshot/config. Document checkpoint/watermark recovery and selected-date/partition reprocessing.

## Acceptance criteria
1. Bronze preserves source records and ingestion metadata.
2. Silver enforces schema, deterministic deduplication and quarantine with reasons.
3. Gold outputs have declared grain and correct transaction sign/business semantics.
4. Reprocessing the same batch does not duplicate silver/gold results.
5. Compatible schema additions follow policy; breaking changes fail safely.
6. Reconciliation explains input, accepted, rejected and filtered records.
7. Partitioning is justified with query patterns and measured file/partition characteristics.
8. Tests cover duplicate keys, late updates, invalid amounts, schema changes, reruns, empty input and aggregation correctness.

## Required evidence and change request
Submit layer architecture, schema contracts, dictionary, transformation code, sample bronze/silver/gold outputs, reconciliation, tests, benchmark methodology/results and recovery runbook. Include local-environment limitations.

**Change request:** Add a chargeback event and change merchant category from string to reference code. Provide a compatible schema migration, reference mapping, historical backfill impact and regression tests.

**Interview topics:** bronze/silver/gold, Spark lazy evaluation, narrow vs wide transformations, shuffle, partition sizing, schema evolution, incremental merge, deterministic deduplication, small files, lineage and benchmark validity.

## Resume integrity
This is an independent simulated portfolio project, not a real financial institution deployment. Claim only code and results personally implemented and measured.

## Implementation blueprint — Spark engineering and lakehouse proof

Define transaction grain, source contract, partition strategy and multiple deterministic data volumes. Land immutable Bronze data with source file, batch ID and schema version. Build Silver with explicit casting, normalization, deduplication, quarantine and late-data policy. Build Gold marts with declared grain and no double counting. Implement incremental processing and schema evolution; distinguish compatible additions from breaking changes. Measure partitioning, file sizes, shuffle, skew and runtime before/after tuning. Reconcile Bronze-to-Silver-to-Gold counts and values.

Implement read_bronze, validate_schema, standardize_transactions, deduplicate_transactions, write_silver, build_gold_marts, reconcile_layers and profile_spark_job. Avoid collecting large datasets to the driver.

Test corrupt records, schema addition/type break, duplicate IDs, late events, null partition keys, skew, empty input, repeat batch and interrupted writes. If using a transactional lakehouse format, document its actual guarantees; plain Parquet is not transactional.

Evidence: layer contracts, sample outputs, Spark execution plan, partition/file profile, reconciliation, tests and benchmark with hardware/data/Spark settings.
