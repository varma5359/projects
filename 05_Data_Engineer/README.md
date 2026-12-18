# Data Engineer — Five Industry-Simulated Portfolio Projects

**Audience:** Freshers and candidates building practical Data Engineering capability.  
**Role focus:** reliable ingestion, contracts, transformation, storage, orchestration, streaming, warehouse modeling, data quality, recovery and operational ownership.

These are five distinct simulated client assignments, not completed reference solutions. Use synthetic or licensed/public data only. A portfolio assignment is not paid employment or proof of production experience.

## Project portfolio

| ID | Simulated engagement | Main engineering capability | Primary evidence |
|---|---|---|---|
| DE-MP-01 | Northstar Retail Group — Multi-Source Retail Data Engineering Platform | CSV/API/relational ingestion, contracts, incremental batch and reconciliation | Idempotent loads, schema handling, lineage and batch recovery |
| DE-MP-02 | CartOrbit Commerce — Real-Time E-Commerce Event Processing Pipeline | Kafka-compatible streaming, event contracts, consumers, event-time processing and DLQ | Duplicate-safe processing, replay correctness, lag and latency |
| DE-MP-03 | Meridian Wholesale Distribution — Enterprise Sales Data Warehouse and BI Platform | Dimensional modeling, SQL ELT, SCD, grain and financial reconciliation | Correct fact grain, historical dimensions, KPI correctness and no join fan-out |
| DE-MP-04 | BluePeak Logistics Network — Orchestrated ETL and Data Quality Operations Platform | Airflow orchestration, dependencies, quality gates, retries, backfills and alerts | Failed-run recovery, safe backfills, quality metrics and runbook |
| DE-MP-05 | CedarWave Financial Services — Customer Transaction Lakehouse with Spark | PySpark, bronze/silver/gold, schema evolution, incremental processing and partitioning | Reproducible transformations, reconciliation and measured performance |

## Project boundaries

- **DE-MP-01:** multi-source batch ingestion and data contracts. Orchestration supports the pipeline but is not the main subject.
- **DE-MP-02:** event-driven streaming semantics, consumer reliability and replay; not generic scheduled ETL.
- **DE-MP-03:** warehouse modeling, fact grain, historical dimensions and trusted SQL metrics. BI is a consumer, not the main deliverable.
- **DE-MP-04:** scheduled workflow operations and safe recovery. The central deliverable is orchestration/data operations, not a new warehouse design.
- **DE-MP-05:** distributed Spark processing, lakehouse layers, schema evolution and performance. Local Parquet does not provide all transactional guarantees of a managed lakehouse format.

## Common engineering expectations

Every project must include:
1. Simulated stakeholder brief, assumptions, scope, exclusions and measurable acceptance criteria.
2. Source schemas/data dictionary, record grain, keys, types, timestamp and currency rules where relevant.
3. Architecture and repository structure with modular, testable functions.
4. Config-driven behavior where source mappings, paths, thresholds, schedules or schemas may change.
5. Raw-data preservation, lineage, structured logging and actionable failure handling.
6. Unit and integration tests for normal, invalid, duplicate, late, empty and failure scenarios as applicable.
7. Reconciliation and data-quality evidence; never silently discard records.
8. Reproducible setup/run instructions, sample data, operational runbook and controlled change request.
9. Technical demo and interview explanation of design choices and trade-offs.

## Suggested technology stack

Python, SQL, relational databases, REST APIs, Git, Docker, Airflow, Kafka-compatible messaging, Spark/PySpark, Parquet and a warehouse/lakehouse storage layer. Use only technologies taught in the matching TechPhile curriculum as mandatory requirements. Untaught managed cloud services and paid platforms are optional; every brief should remain demonstrable locally.

## Completion and resume-readiness

A project is not complete because a tutorial was followed or a folder exists. The candidate must demonstrate a working artifact, actual tests, data reconciliation, failure recovery and individual contribution. Record real dataset sizes, runtimes and benchmark environment. Never invent throughput, SLA, cost savings, business impact or production deployment.

## Mentor review boundary

The mentor reviews submitted code and text evidence; it does not execute pipelines, SQL, Spark jobs, broker infrastructure or deployments. Include actual command output and reproducible instructions. Binary dashboards/screenshots should have text-based definitions and evidence.

## Detailed project briefs

- [DE-MP-01 — Multi-Source Retail Data Engineering Platform](DE-MP-01_multi-source-retail-data-engineering-platform/PROJECT_BRIEF.md)
- [DE-MP-02 — Real-Time E-Commerce Event Processing Pipeline](DE-MP-02_real-time-e-commerce-event-processing-pipeline/PROJECT_BRIEF.md)
- [DE-MP-03 — Enterprise Sales Data Warehouse and BI Platform](DE-MP-03_enterprise-sales-data-warehouse-and-bi-platform/PROJECT_BRIEF.md)
- [DE-MP-04 — Orchestrated ETL and Data Quality Operations Platform](DE-MP-04_orchestrated-etl-and-data-quality-operations-platform/PROJECT_BRIEF.md)
- [DE-MP-05 — Customer Transaction Lakehouse with Spark](DE-MP-05_customer-transaction-lakehouse-with-spark/PROJECT_BRIEF.md)

## Strong implementation standard

All five assignments must become runnable, testable data systems—not just architecture documents or tool demonstrations.

- Provide reproducible local setup, pinned dependencies, .env.example, safe sample configuration and clear run commands.
- Define source-to-target contracts: grain, keys, types, nullability, timezone, currency/decimal rules and schema-version policy.
- Separate ingestion, validation, transformation, loading, orchestration and observability into testable modules.
- Preserve raw data; record lineage, batch/run IDs, row counts and row-level quarantine reasons.
- Demonstrate idempotent reruns, bounded retries, restart/recovery and safe watermark/offset advancement.
- Reconcile all source records as accepted, rejected, intentionally filtered or pending with a reason.
- Include unit/integration tests, failure injection, operational runbook and measured local execution evidence.
- Record actual dataset size, runtime, throughput/latency, machine configuration and limitations. Never invent production scale or business impact.

Experience progression: 0–1 year completes one pipeline path; 1–2 years adds multiple sources, incremental processing, quality gates and recovery; 2–3 years demonstrates orchestration/streaming/distributed processing, schema evolution, observability and performance trade-offs. Paid cloud services are optional; local implementations are valid.
