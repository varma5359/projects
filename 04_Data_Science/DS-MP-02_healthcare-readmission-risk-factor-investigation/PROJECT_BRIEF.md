# DS-MP-02 — Healthcare Readmission Risk-Factor Investigation

**Simulated client:** Lakeshore Regional Care Network  
**Industry:** Healthcare operations / population health  
**Level:** Beginner-to-intermediate, with optional advanced extensions  
**Project type:** End-to-end applied Data Science investigation  
**Data policy:** Synthetic or appropriately licensed/public data only; never commit personal, confidential or regulated records.

## 1. Client scenario

Lakeshore is a fictional hospital network reviewing 30-day unplanned readmissions among adult inpatient discharges. Operations leaders want to understand cohort composition, outcome rates, missingness and factors associated with readmission to prioritize quality-improvement questions. This is retrospective analysis, not a clinical decision tool.

This is a fictional portfolio engagement, not paid employment, a real client engagement or a production deployment.

## 2. Business objective

Convert a business question into a defined analytical dataset, validated methodology, defensible findings and a practical decision recommendation. Demonstrate why the method is appropriate, what uncertainty remains and what the business should do next—not just charts or a model.

## 3. Stakeholders and discovery

Primary stakeholders: business sponsor, domain/operations manager, data owner, Data Science lead and decision-maker. Record answers to at least these discovery questions before implementation:

1. What is the eligible discharge cohort and 30-day follow-up definition?
2. What is the overall readmission proportion with a confidence interval?
3. How do rates vary by age band, length of stay, discharge disposition and comorbidity count?
4. Which variables have substantial missingness or inconsistent coding?
5. Do associations remain after adjusting for a documented set of covariates?
6. Which groups are too small or incomplete for responsible interpretation?

Also document the sponsor's decision, reporting cadence, access constraints, success measures, assumptions, exclusions and sign-off owner.

## 4. Scope

**In scope:** problem framing; requirements and acceptance criteria; data inventory/dictionary; quality assessment; reproducible preparation; exploratory and statistical analysis; validation; visual communication; evidence-backed findings; report and handover.

**Out of scope:** confidential real client data; unsupported causal claims; unnecessary cloud/MLOps/deep-learning infrastructure; unsupported production-readiness or business-impact claims. Advanced tools are optional unless verified as taught in the TechPhile Data Science curriculum.

## 5. Data specification

Use documented synthetic data generation or public/permitted sources. These minimum tables define the analytical contract; add fields only with a documented reason.

| `discharges.csv` | `encounter_id`, synthetic `patient_key`, `admission_date`, `discharge_date`, `age_band`, `sex_category`, `admission_type`, `length_of_stay_days`, `discharge_disposition`, `prior_admissions_12m`, `comorbidity_count`, `readmitted_30d`, `followup_observed` |
| `facility.csv` | `facility_id`, `facility_type`, `region_group` |
| `encounter_facility.csv` | `encounter_id`, `facility_id` |
| `data_dictionary.csv` | `field_name`, `definition`, `type`, `allowed_values`, `missingness_note` |

### Data quality and modelling rules
- Preserve immutable raw inputs and write processed data separately.
- Record row counts, unique keys, missingness, duplicates, invalid values and join coverage before/after transformations.
- Declare grain and primary/foreign keys for every table. Check join cardinality to prevent duplicated facts and inflated measures.
- Maintain a dictionary with type, definition, unit, allowed values, null meaning and derivation.
- Make date ranges, eligibility/cohort rules and exclusions explicit; never silently drop records.

## 6. Required analytical methodology

- Use synthetic or properly de-identified teaching data only. No names, addresses, record numbers or free-text clinical notes.
- Define analysis unit, eligible discharge, index encounter, exclusions, outcome window and handling of transfers/readmissions before calculating rates.
- Prevent patient leakage across derived cohorts; distinguish encounter-level from patient-level rates.
- Audit missingness, impossible dates, invalid stay lengths, duplicate encounters and inconsistent categories.
- Report proportions with confidence intervals; compare groups using appropriate tests and effect sizes.
- Optional adjusted analysis may use interpretable logistic regression with reference categories, missing-data strategy, collinearity checks and calibration caveats.
- Discuss selection bias, confounding, measurement error, follow-up completeness and subgroup uncertainty.
- No diagnosis, treatment recommendation, causal claim or individual risk score.

Every statistical result must state population, sample size, estimate, uncertainty and assumptions. A p-value alone is not a business conclusion. Separate descriptive findings, statistical associations and causal conclusions.

## 7. Required deliverables

- Cohort definition and analysis protocol.
- Synthetic data dictionary, privacy statement and missingness/quality report.
- Reproducible cohort-building pipeline.
- Descriptive analysis with rates, confidence intervals and subgroup comparisons.
- Optional adjusted association model with diagnostics.
- Executive report describing findings, uncertainty, bias risks and safe follow-up questions.
- Stakeholder handover stating that findings must not guide individual clinical decisions.

## 8. Required Python function interfaces

Implement these reusable functions in Python modules. Typed parameters may be added, but preserve names and documented return behavior for consistent review.

| `load_healthcare_data(data_dir)` | Load synthetic cohort tables and schema. |
| `define_readmission_cohort(discharge_df)` | Apply explicit eligibility and index-discharge rules. |
| `validate_encounter_records(df)` | Check date logic, duplicates, categories and ranges. |
| `audit_missingness(df)` | Summarize missing counts/percentages overall and by group. |
| `calculate_readmission_rate(df, group_cols=None)` | Return numerator, denominator, rate and confidence interval. |
| `compare_risk_factors(df, factor_cols)` | Return estimates, effect sizes and test details. |
| `build_adjusted_association_model(df)` | Optional baseline model with reproducible diagnostics. |
| `export_healthcare_report(results, output_dir)` | Save tables and report-ready outputs. |

Functions need docstrings, input/output expectations and deterministic behavior where possible. Separate data access, validation, statistical calculations and presentation. Notebooks should orchestrate and explain analysis rather than contain the entire application in one unstructured script.

## 9. Recommended project structure

```text
healthcare_readmission_investigation/
├── README.md
├── requirements.txt
├── data/{raw,processed,sample}/
├── docs/{cohort-and-outcome-protocol,data-dictionary,privacy-and-ethics,analysis-decisions}.md
├── notebooks/01_cohort_and_quality.ipynb
├── notebooks/02_descriptive_analysis.ipynb
├── notebooks/03_adjusted_associations.ipynb  # optional
├── src/{cohort,validation,statistics,reporting}.py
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

- [ ] Only synthetic/de-identified educational data is used.
- [ ] Cohort, index encounter, outcome window, exclusions and follow-up denominator are explicit.
- [ ] Encounter and patient denominators are not confused.
- [ ] Rates show numerator, denominator and uncertainty; small cells are suppressed/grouped by documented rule.
- [ ] Missingness and data-quality limitations are quantified.
- [ ] Any model is exploratory, has diagnostics and is not a clinical decision system.
- [ ] No causal, diagnostic, treatment or patient-level recommendation is made.
- [ ] Pipeline and report reproduce from a clean environment.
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

## 1. Experience-level implementation pathway (0–3 years)

### 0–1 years — complete the analytical baseline
Understand the client question, observation unit, source fields and outcome definition. Profile and clean the supplied/synthetic data, conduct the stated exploratory analysis, build the required descriptive or baseline analytical method, and communicate findings with limitations. For sensitive domains, keep outputs descriptive and within the non-clinical/non-advisory boundaries stated above.

### 1–2 years — make the analysis reproducible
Separate preparation, feature construction, analysis and reporting into reusable steps. Use the validation strategy appropriate to the data (for example, time-aware or group-aware splits where the brief requires them), compare against a defensible baseline, quantify uncertainty, inspect errors and document sensitivity to assumptions. Reconcile important totals and rerun the workflow from a clean environment.

### 2–3 years — improve analytical robustness
Within the same problem scope, strengthen data lineage, reproducibility, statistical validity, robustness checks, subgroup/error analysis, privacy controls and operational handover. Explain limitations, uncertainty and decision risk. Add monitoring or automation only where the existing brief requires an operational pipeline; do not turn an analysis project into a new product.

### Technology tier rule
- **Core:** languages, libraries, analytical methods and storage/visualization tools explicitly marked required or primary in this brief.
- **Supporting:** named tools for notebooks, version control, tests, reports and reproducible execution.
- **Optional stretch:** techniques or platforms explicitly marked optional/advanced; these are not required for the baseline result.
- Do not add a new model family, cloud platform or orchestration framework unless it is already part of the stated scope.
