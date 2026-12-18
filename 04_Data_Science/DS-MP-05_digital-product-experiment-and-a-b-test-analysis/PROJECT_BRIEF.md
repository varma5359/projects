# DS-MP-05 — Digital Product Experiment and A/B Test Analysis

**Simulated client:** Orbit Digital Products  
**Industry:** Digital product experimentation  
**Level:** Beginner-to-intermediate, with optional advanced extensions  
**Project type:** End-to-end applied Data Science investigation  
**Data policy:** Synthetic or appropriately licensed/public data only; never commit personal, confidential or regulated records.

## 1. Client scenario

Orbit is a fictional subscription software company testing a redesigned onboarding flow. Product leadership needs to decide whether the new experience improves activation without harming downstream quality. Unlike a campaign dashboard, this project centers on experimental design, randomized assignment, inference and a pre-agreed ship/no-ship decision.

This is a fictional portfolio engagement, not paid employment, a real client engagement or a production deployment.

## 2. Business objective

Convert a business question into a defined analytical dataset, validated methodology, defensible findings and a practical decision recommendation. Demonstrate why the method is appropriate, what uncertainty remains and what the business should do next—not just charts or a model.

## 3. Stakeholders and discovery

Primary stakeholders: business sponsor, domain/operations manager, data owner, Data Science lead and decision-maker. Record answers to at least these discovery questions before implementation:

1. What are the hypothesis, experimental unit, eligible population and primary outcome?
2. Was assignment randomized and balanced on pre-treatment characteristics?
3. Are sample size, power and minimum detectable effect adequate?
4. What is the estimated treatment effect with confidence interval and practical significance?
5. Did guardrails such as error rate, early cancellation or support contact worsen?
6. Are there sample-ratio mismatch, exposure, logging or missing-outcome problems?
7. Should the team ship, reject, continue or redesign under the pre-agreed decision rule?

Also document the sponsor's decision, reporting cadence, access constraints, success measures, assumptions, exclusions and sign-off owner.

## 4. Scope

**In scope:** problem framing; requirements and acceptance criteria; data inventory/dictionary; quality assessment; reproducible preparation; exploratory and statistical analysis; validation; visual communication; evidence-backed findings; report and handover.

**Out of scope:** confidential real client data; unsupported causal claims; unnecessary cloud/MLOps/deep-learning infrastructure; unsupported production-readiness or business-impact claims. Advanced tools are optional unless verified as taught in the TechPhile Data Science curriculum.

## 5. Data specification

Use documented synthetic data generation or public/permitted sources. These minimum tables define the analytical contract; add fields only with a documented reason.

| `experiment_assignments.csv` | `experiment_id`, synthetic `user_id`, `variant`, `assigned_at`, `eligible_flag`, `platform`, `country_group`, `new_or_returning` |
| `user_outcomes.csv` | `user_id`, `signup_at`, `activated_flag`, `activation_timestamp`, `sessions_7d`, `cancelled_14d`, `support_contact_7d` |
| `experiment_config.csv` | `experiment_id`, `start_date`, `end_date`, `randomization_unit`, `primary_metric`, `planned_mde`, `target_power`, `alpha` |
| `exposure_events.csv` | `user_id`, `experiment_id`, `variant`, `exposed_at`, `event_name` |

### Data quality and modelling rules
- Preserve immutable raw inputs and write processed data separately.
- Record row counts, unique keys, missingness, duplicates, invalid values and join coverage before/after transformations.
- Declare grain and primary/foreign keys for every table. Check join cardinality to prevent duplicated facts and inflated measures.
- Maintain a dictionary with type, definition, unit, allowed values, null meaning and derivation.
- Make date ranges, eligibility/cohort rules and exclusions explicit; never silently drop records.

## 6. Required analytical methodology

- Write a pre-analysis plan before examining outcomes: hypothesis, unit, eligibility, assignment, primary metric, guardrails, alpha, power, MDE, duration and stopping rule.
- Validate one assignment per experimental unit, assignment/exposure consistency, sample-ratio mismatch and event completeness.
- Calculate baseline conversion and sample size using documented two-proportion power assumptions.
- Estimate intention-to-treat effect; report absolute/relative differences, confidence intervals, p-values and practical significance.
- Select tests for outcome type/design and handle repeated observations at user level correctly.
- Evaluate guardrails and multiplicity; document adjustment or hierarchical testing.
- Pre-specify segments; treat underpowered or post-hoc segments as exploratory.
- Check novelty effects, exposure compliance, missing events, instrumentation changes, peeking and early stopping.
- Role boundary: DA-MP-05 is campaign/funnel reporting; this project is experimental validity, causal estimand and inference.

Every statistical result must state population, sample size, estimate, uncertainty and assumptions. A p-value alone is not a business conclusion. Separate descriptive findings, statistical associations and causal conclusions.

## 7. Required deliverables

- Experiment brief and pre-analysis plan.
- Synthetic assignment/exposure/outcome data dictionary and instrumentation QA report.
- Randomization and sample-ratio mismatch checks.
- Sample-size and power calculation with assumptions.
- Reproducible inference for primary metric and guardrails.
- Decision memo using pre-agreed criteria, confidence intervals and practical significance.
- Post-experiment recommendations and stakeholder handover.

## 8. Required Python function interfaces

Implement these reusable functions in Python modules. Typed parameters may be added, but preserve names and documented return behavior for consistent review.

| `load_experiment_data(data_dir)` | Load assignments, outcomes, exposures and config. |
| `validate_experiment_design(assignments, exposures, config)` | Check assignment uniqueness, variant mapping and exposure integrity. |
| `check_sample_ratio_mismatch(assignments, expected_ratio)` | Compare observed allocation with expected allocation. |
| `calculate_required_sample_size(baseline_rate, mde, alpha, power)` | Return sample-size estimate and assumptions. |
| `estimate_binary_treatment_effect(df, outcome_col)` | Return ITT effects, confidence interval and test details. |
| `evaluate_experiment_guardrails(df, guardrail_cols)` | Summarize treatment/control guardrail differences. |
| `make_experiment_decision(results, decision_rules)` | Apply documented ship/continue/stop rules. |
| `export_experiment_decision_memo(results, output_dir)` | Save tables and memo-ready outputs. |

Functions need docstrings, input/output expectations and deterministic behavior where possible. Separate data access, validation, statistical calculations and presentation. Notebooks should orchestrate and explain analysis rather than contain the entire application in one unstructured script.

## 9. Recommended project structure

```text
digital_product_experiment/
├── README.md
├── requirements.txt
├── data/{raw,processed,sample}/
├── docs/{experiment-brief,pre-analysis-plan,metric-definitions,instrumentation-qa,decision-rules}.md
├── notebooks/01_design_and_data_checks.ipynb
├── notebooks/02_power_and_sample_size.ipynb
├── notebooks/03_experiment_inference.ipynb
├── src/{validation,power,inference,decision}.py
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

- [ ] Pre-analysis plan defines hypothesis, unit, eligible population, primary metric, guardrails, alpha, power, MDE and stopping rule.
- [ ] Assignment integrity and sample-ratio mismatch are checked before outcome interpretation.
- [ ] Sample-size assumptions and achieved sample size are reported.
- [ ] Primary result includes absolute/relative effect, confidence interval, p-value and sample counts.
- [ ] Intention-to-treat is used unless another estimand is justified.
- [ ] Guardrails, instrumentation, multiple metrics and segment limitations are reviewed.
- [ ] Decision follows pre-agreed rules and separates statistical from practical significance.
- [ ] Causal claims match the randomized design and its limitations.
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
