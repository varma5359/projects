# DS-MP-04 — Manufacturing Quality and Defect Root-Cause Analysis

**Simulated client:** Apex Components Manufacturing  
**Industry:** Industrial quality analytics  
**Level:** Beginner-to-intermediate, with optional advanced extensions  
**Project type:** End-to-end applied Data Science investigation  
**Data policy:** Synthetic or appropriately licensed/public data only; never commit personal, confidential or regulated records.

## 1. Client scenario

Apex is a fictional precision-component manufacturer. Quality managers report fluctuating defect rates across lines, shifts, machines and material batches. The team must establish a reliable baseline, identify patterns and develop testable hypotheses for engineering investigation. Statistical signals must not be presented as proven causes.

This is a fictional portfolio engagement, not paid employment, a real client engagement or a production deployment.

## 2. Business objective

Convert a business question into a defined analytical dataset, validated methodology, defensible findings and a practical decision recommendation. Demonstrate why the method is appropriate, what uncertainty remains and what the business should do next—not just charts or a model.

## 3. Stakeholders and discovery

Primary stakeholders: business sponsor, domain/operations manager, data owner, Data Science lead and decision-maker. Record answers to at least these discovery questions before implementation:

1. What are first-pass yield and defect rates by line, shift, machine, product and batch?
2. Which defect types contribute most to total defects and scrap cost?
3. Are measurements or defect rates changing over time?
4. Do process measurements differ between conforming and defective units?
5. Are group differences meaningful after accounting for sample size?
6. Which findings require controlled engineering experiments rather than immediate process changes?

Also document the sponsor's decision, reporting cadence, access constraints, success measures, assumptions, exclusions and sign-off owner.

## 4. Scope

**In scope:** problem framing; requirements and acceptance criteria; data inventory/dictionary; quality assessment; reproducible preparation; exploratory and statistical analysis; validation; visual communication; evidence-backed findings; report and handover.

**Out of scope:** confidential real client data; unsupported causal claims; unnecessary cloud/MLOps/deep-learning infrastructure; unsupported production-readiness or business-impact claims. Advanced tools are optional unless verified as taught in the TechPhile Data Science curriculum.

## 5. Data specification

Use documented synthetic data generation or public/permitted sources. These minimum tables define the analytical contract; add fields only with a documented reason.

| `production_runs.csv` | `run_id`, `production_date`, `line_id`, `shift_id`, `machine_id`, `product_id`, `batch_id`, `units_started`, `units_inspected`, `units_passed_first_time`, `units_reworked`, `units_scrapped` |
| `inspection_records.csv` | `inspection_id`, `run_id`, `unit_sequence`, `defect_flag`, `defect_code`, `measurement_a`, `measurement_b`, `measurement_c`, `inspection_timestamp` |
| `process_conditions.csv` | `run_id`, `temperature_setpoint`, `pressure_setpoint`, `cycle_time_seconds`, `operator_experience_band` |
| `defect_codes.csv` | `defect_code`, `defect_description`, `severity_band`, `standard_scrap_cost` |

### Data quality and modelling rules
- Preserve immutable raw inputs and write processed data separately.
- Record row counts, unique keys, missingness, duplicates, invalid values and join coverage before/after transformations.
- Declare grain and primary/foreign keys for every table. Check join cardinality to prevent duplicated facts and inflated measures.
- Maintain a dictionary with type, definition, unit, allowed values, null meaning and derivation.
- Make date ranges, eligibility/cohort rules and exclusions explicit; never silently drop records.

## 6. Required analytical methodology

- Define production run, inspected unit, first-pass yield, rework, scrap and defect rate; validate count consistency.
- Preserve traceability from inspections to runs; check duplicates, missing batches, invalid measurements and defect codes.
- Build Pareto analysis for defect types and loss categories with denominators and cumulative contribution.
- Plot distributions and trends by line, shift, machine and product; use control charts only when subgrouping and assumptions are appropriate.
- Use tests and effect sizes for selected comparisons; address multiple comparisons or label exploratory analysis.
- Distinguish special-cause signals from stable variation; do not claim capability without specification limits and measurement-system evidence.
- Create a root-cause hypothesis register with evidence, alternatives, confidence and proposed validation experiment.
- No causal claim from observational correlation; no machine-setting changes without engineering approval.

Every statistical result must state population, sample size, estimate, uncertainty and assumptions. A p-value alone is not a business conclusion. Separate descriptive findings, statistical associations and causal conclusions.

## 7. Required deliverables

- Client discovery, process context, metric definitions and analysis plan.
- Data dictionary, quality checks and traceable cleaning pipeline.
- Quality KPI report and Pareto analysis.
- Time-series/process monitoring analysis with justified chart selection.
- Statistical comparison notebook with effect sizes and uncertainty.
- Root-cause hypothesis register and controlled validation proposal.
- Quality manager handover and limitations report.

## 8. Required Python function interfaces

Implement these reusable functions in Python modules. Typed parameters may be added, but preserve names and documented return behavior for consistent review.

| `load_manufacturing_data(data_dir)` | Load production, inspection, process and defect tables. |
| `validate_production_counts(runs_df)` | Check started/inspected/passed/reworked/scrapped rules. |
| `validate_inspection_records(inspections_df, runs_df)` | Check keys, duplicates, defect codes and ranges. |
| `calculate_quality_kpis(runs_df, inspections_df)` | Calculate first-pass yield, defect, rework and scrap rates. |
| `build_defect_pareto(inspections_df, defect_codes_df)` | Return ranked defect contribution and cumulative percentage. |
| `compare_process_groups(df, group_col, metric_col)` | Return sample sizes, effect estimates and test metadata. |
| `prepare_process_monitoring_data(df, subgroup_col)` | Prepare data for a justified control chart. |
| `export_quality_findings(results, output_dir)` | Save outputs and report evidence. |

Functions need docstrings, input/output expectations and deterministic behavior where possible. Separate data access, validation, statistical calculations and presentation. Notebooks should orchestrate and explain analysis rather than contain the entire application in one unstructured script.

## 9. Recommended project structure

```text
manufacturing_quality_analysis/
├── README.md
├── requirements.txt
├── data/{raw,processed,sample}/
├── docs/{process-and-quality-context,metric-definitions,data-dictionary,hypothesis-register}.md
├── notebooks/01_quality_and_data_checks.ipynb
├── notebooks/02_defect_and_process_analysis.ipynb
├── notebooks/03_statistical_investigation.ipynb
├── src/{validation,quality_metrics,statistics,monitoring}.py
├── reports/
├── tests/
└── outputs/
```

Adapt only when justified; do not create empty folders. Keep large raw data out of version control and provide a small synthetic sample or generator for reproducibility.

## 10. Technology stack

**Core:** Python, Pandas, NumPy, Jupyter Notebook, Matplotlib/Seaborn, SciPy/statistics and pytest or equivalent validation.  
**Optional presentation:** Streamlit for an interactive analytical summary where useful and covered by the role curriculum. A notebook and report are sufficient when a dashboard adds little value.  
**Optional stretch:** Additional statistical modelling/deployment tools only when labeled optional.

Use concepts and tools taught in the matching TechPhile Data Science curriculum. Do not make an untaught tool a mandatory dependency.

## 11. Validation and testing

Include reproducible checks for required columns/types/keys/allowed values; missingness and duplicate handling; invalid dates/ranges and referential integrity; analytical grain and join cardinality; hand-calculated examples for core metrics/statistics; empty groups, zero denominators, small samples and missing periods; and reproducibility of generated datasets and outputs.

Record actual command, environment, date and result. Do not claim tests passed unless executed. Include expected-versus-actual checks for key calculations.

## 12. Acceptance criteria

- [ ] KPI numerators/denominators reconcile to production and inspection records.
- [ ] Inspection rows retain traceability to runs, batches, machines and shifts.
- [ ] Pareto ranking includes cumulative contribution.
- [ ] Control-chart type and assumptions are justified; control limits are not confused with specification limits.
- [ ] Comparisons include sample sizes, effect sizes and uncertainty.
- [ ] Root-cause statements are hypotheses unless validated experimentally.
- [ ] Recommendations require engineering review and propose a testable follow-up.
- [ ] Analysis reruns with documented commands and consistent outputs.
- [ ] README explains business problem, setup, data provenance, run commands, outputs, findings, limitations and next steps.
- [ ] A stakeholder can understand the recommendation without reading the notebook line by line.
- [ ] A reviewer can reproduce the analysis from documented inputs and commands.
- [ ] Resume claims are limited to personally completed and verifiable work.

## 13. Controlled change request

After baseline analysis, document one realistic stakeholder change (for example, a new segment, revised reporting window or additional guardrail). Assess impact on data, assumptions, code, tests and conclusions. Preserve the baseline result and record regression evidence.

## 14. Final stakeholder handover

Provide executive summary, decision requested, key findings with uncertainty, limitations, recommended next action, reproducibility instructions and open questions. Explain what evidence would change the conclusion. Include a short demonstration and prepare to defend data preparation, method selection, assumptions, validation and trade-offs in an interview.

## 15. Mentor review evidence boundary

A mentor can review submitted files and written evidence but cannot assume code, notebooks, tests or dashboards have executed correctly. Include actual logs, result tables, screenshots where useful and reproducible commands. Binary dashboards need exported evidence and written explanation.

## 16. Resume integrity

This is an independent simulated portfolio project. Never present the fictional organization as an employer or real client. Do not invent sample sizes, significance, model performance, savings or business outcomes. Report only results from your own reproducible implementation.
