# Data Science — Five Industry-Style Portfolio Projects

**Audience:** Freshers and candidates building evidence for Data Science developer roles.  
**Core tools:** Python, Pandas, NumPy, Jupyter, Matplotlib/Seaborn, SciPy/statistics, logging, configuration and pytest.  
**Project model:** Fictional client scenarios using synthetic or public/permitted data.

These are independent Data Science project briefs. They are not completed implementations. Each project requires the learner to build and demonstrate the documented workflow before describing it as completed experience.

## Project catalogue

| ID | Project | Main capability |
|---|---|---|
| DS-MP-01 | [Retail Pricing and Promotion Effectiveness Study](DS-MP-01_retail-pricing-and-promotion-effectiveness-study/PROJECT_BRIEF.md) | Pricing/promotion analysis, margin trade-offs, statistical comparisons and experiment proposal |
| DS-MP-02 | [Healthcare Readmission Risk-Factor Investigation](DS-MP-02_healthcare-readmission-risk-factor-investigation/PROJECT_BRIEF.md) | Cohort design, prevalence, confidence intervals, missingness, bias and adjusted associations |
| DS-MP-03 | [Dynamic Financial Market Risk Analytics and Data Quality Pipeline](DS-MP-03_financial-portfolio-risk-and-volatility-analysis/PROJECT_BRIEF.md) | Multi-source ingestion, dynamic profiling, schema mapping, safe cleaning, quarantine, reconciliation and financial risk analysis |
| DS-MP-04 | [Manufacturing Quality Intelligence and Automated Data Preparation Pipeline](DS-MP-04_manufacturing-quality-and-defect-root-cause-analysis/PROJECT_BRIEF.md) | Multi-source industrial data, unit normalization, event cleaning, schema drift, quality metrics and root-cause investigation |
| DS-MP-05 | [Customer Lifetime Value and Retention Economics Analytics Pipeline](DS-MP-05_digital-product-experiment-and-a-b-test-analysis/PROJECT_BRIEF.md) | Customer/billing data integration, dynamic cleaning, event reconciliation, cohort retention and customer value analysis |

## Project portfolio design

- **DS-MP-01 and DS-MP-02 are retained.** Their current retail pricing and healthcare readmission investigation briefs remain unchanged.
- **DS-MP-03, DS-MP-04 and DS-MP-05 are redesigned** around reusable, configuration-driven data preparation pipelines.
- Each redesigned project must ingest changing source files, profile columns dynamically, map known schema variations, validate data contracts, clean only under explicit rules, quarantine invalid records and reconcile row counts before analysis.
- The three projects use different business domains and data challenges: market time series, industrial events/measurements, and subscription/customer billing events.
- These are Data Science pipelines—not the separate Data Engineer or MLOps/LLMOps role tracks. The focus is trustworthy analytical data and defensible investigation, not orchestration platforms or production model operations.

## Shared engineering standard for DS-MP-03 to DS-MP-05

Every implementation should demonstrate:

1. **Raw-data preservation:** never overwrite source files; retain source and batch identifiers.
2. **Dynamic profiling:** inspect every incoming column for types, nulls, uniqueness, ranges, category drift and parse failures.
3. **Configuration-driven schema mapping:** support documented aliases and reordered columns; never guess ambiguous meanings.
4. **Explicit cleaning policy:** distinguish missing, zero, invalid and not-applicable values. No blanket `dropna()`, silent row deletion or blind outlier removal.
5. **Quarantine:** retain rejected records with source, row/event key, failed rule and reason.
6. **Data contracts:** required/optional fields, canonical types, keys, allowed values, ranges, units and referential integrity.
7. **Reconciliation and lineage:** input = accepted + quarantined + documented duplicates; record batch, configuration version and run status.
8. **Safe reruns:** deterministic transformations and idempotent batch processing.
9. **Modular Python:** reusable functions, type hints, docstrings, configuration, structured logging and actionable exceptions.
10. **Testing:** unit and integration tests for schema drift, malformed values, duplicates, missingness, edge cases and analytical calculations.
11. **Analysis after quality gates:** notebooks consume validated analytical outputs; they do not hide all ingestion and cleaning logic.
12. **Evidence-based handover:** include actual run logs, data-quality reports, output samples, assumptions and limitations.

## Role boundaries

- **Data Analyst:** KPI reporting, campaign/funnel reporting, business performance and dashboard communication.
- **Data Science:** statistical investigation, uncertainty, cohort analysis, hypothesis testing, analytical pipeline development and evidence-backed recommendations.
- **Data Engineer:** data platform design, large-scale ingestion, storage/warehouse/lakehouse modelling, orchestration, reliability and recovery.
- **Machine Learning Engineer:** predictive model development, feature/model pipelines, serving contracts and model monitoring.
- **MLOps/LLMOps Engineer:** model lifecycle reproducibility, CI/CD, deployment, evaluation, monitoring and incident operations.

## Completion and experience standard

A project brief alone is not professional experience. A learner may describe a project as an independent portfolio project after personally implementing it and being able to demonstrate:
- source contracts and data dictionary;
- reproducible ingestion, cleaning and validation;
- schema-change handling and quarantine evidence;
- tests and actual run results;
- analysis, uncertainty and limitations;
- documentation, controlled change request and stakeholder-style handover.

Never describe a fictional organization as an employer or real client. Do not invent sample sizes, model scores, savings, business impact or production use. State only results that can be reproduced from the submitted implementation.

## Data and ethical safeguards

- Use synthetic or public/permitted data only; never commit identifiable or confidential records.
- Healthcare work is retrospective and educational; it is not a clinical decision tool.
- Financial work is historical and educational; it is not investment advice.
- Industrial findings are hypotheses for engineering validation, not automatic machine-control instructions.
- Subscription analytics must use synthetic customer identifiers and must not expose personal data.
- Do not claim causation from observational data or fabricate impact metrics.
