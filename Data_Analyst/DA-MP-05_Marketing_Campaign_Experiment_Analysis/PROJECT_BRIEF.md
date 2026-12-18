# DA-MP-05 — Marketing Campaign Performance and A/B Experiment Analysis

**Career role:** Data Analyst | **Difficulty:** Intermediate–Advanced | **Tools:** SQL, Python, Pandas, statistics, Power BI | **Effort:** 12–14 guided hours

## 1. Company scenario
BrightCart Digital is a fictional online service running paid and owned marketing campaigns. Growth teams have campaign-spend, exposure, session and order exports plus a small A/B test of a landing-page change. Current reports disagree because event tables have different grains and campaign spend is repeated across event-level joins.

The learner acts as a Data Analyst supporting growth marketing. They must build reliable funnel/campaign reporting and assess what the experiment can and cannot establish.

## 2. Business objective
Compare campaign exposures, sessions, completed orders and attributed economics; identify funnel drop-off; evaluate whether the A/B dataset provides evidence of a conversion-rate difference; and decide whether evidence supports rollout or more data is needed. Attributed ROAS is not proof of incremental causal return.

## 3. Stakeholders and discovery
Growth manager: what decisions will the analysis inform? Performance marketer: at what grain is spend recorded? Product manager: what changed between variants? Experiment owner: what is the randomization unit and exposure policy? Finance: how are refunds and completed revenue treated? Confirm attribution window, spend grain, event definitions, assignment unit, outcome window, significance level, refund policy and repeat-user handling.

## 4. Scope and exclusions
**In scope:** event-table analysis, funnel definitions, campaign economics, Python experiment analysis, confidence intervals or a suitable two-proportion test, Power BI reporting and decision memo.

**Out of scope:** causal ROAS claims from attribution, assuming non-significance proves equality, declaring a winning variant without diagnostics, or presenting synthetic results as production evidence.

## 5. Data model and metric definitions
Expected sources may include campaigns (one row/campaign), campaign_spend (campaign/channel/period grain), exposures (one row/event), sessions (one row/session), orders (one row/order) and experiment_assignments (one row/randomized unit or assignment). Document actual grain and keys.

Aggregate each source to a compatible grain before joining. Do not repeat campaign-level spend across exposure/session/order rows.

Define eligible exposures, sessions and completed orders. Conversion rate must state its numerator, denominator and unit. Completed revenue must state refund/status policy. ROAS = attributed revenue ÷ campaign spend, with attribution assumptions visible.

For A/B testing, state randomization unit, primary outcome, hypotheses and significance level before testing. Check sample ratio, repeated users, multiple exposures, cross-variant contamination, missing assignments and independence assumptions. Report effect size and uncertainty, not only a p-value.

## 6. Skill matrix
| Skill | Priority | Outcome |
|---|---|---|
| SQL joins and grain management | Core | Prevent event-table fan-out |
| Funnel/KPI definition | Core | Define valid denominators |
| Campaign economics | Core | Calculate spend, revenue and ROAS |
| Python and Pandas | Core | Prepare experiment data |
| Descriptive statistics | Core | Summarize campaign outcomes |
| Hypothesis testing | Core | Evaluate a stated experiment |
| Confidence intervals/effect size | Core | Communicate uncertainty |
| Power BI dashboarding | Supporting | Present results |
| Experiment diagnostics | Supporting | Check assignment quality |
| Multiple testing/power analysis | Stretch | Understand advanced risks |

## 7. Guided modules
1. Growth business context and decisions.
2. Source systems, keys and event grain.
3. Data-quality and relationship checks.
4. Funnel stages, event eligibility and attribution.
5. SQL campaign analysis with safe aggregation.
6. Campaign economics and ROAS limitations.
7. Experiment design, unit, outcome and hypotheses.
8. Python rates, effect size, confidence intervals and suitable test.
9. Experiment diagnostics and assumptions.
10. Power BI dashboard and evidence-based decision memo.

## 8. Implementation requirements
Load source tables and validate keys, timestamps and relationships. State funnel grain and avoid multiplying spend. Calculate campaign/channel exposures, sessions, completed orders, conversion, revenue, spend and ROAS. Report refunds separately. Inspect experiment assignment and outcome completeness in Python. Define hypotheses before testing; calculate rates, effect and uncertainty; investigate repeated users and contamination. Build Campaign Overview, Funnel, Channel Economics and Experiment Summary pages. Write a decision memo separating supported conclusions, uncertainty, business relevance and next data needed.

## 9. Reference package structure
~~~text
DA-MP-05_Marketing_Campaign_Experiment_Analysis/
├── README.md
├── project.json
├── documentation/
│   ├── 00_business_case_and_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_requirements_and_acceptance.md
│   ├── 03_source_tables_and_event_grain.md
│   ├── 04_data_quality_and_attribution.md
│   ├── 05_funnel_and_campaign_kpis.md
│   ├── 06_experiment_design_and_hypotheses.md
│   ├── 07_statistical_analysis_and_assumptions.md
│   ├── 08_dashboard_and_decision_memo.md
│   └── 09_limitations_and_handover.md
├── data/raw/
├── data/reference/
├── source_code/sql/
├── source_code/notebooks/
├── source_code/src/
├── source_code/power_bi/
├── tests/test_metric_logic.py
├── reports/
│   ├── campaign_summary.md
│   └── experiment_decision_memo.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
~~~

## 10. Acceptance criteria
Source grains and attribution rules are documented; spend is not duplicated; funnel denominator and conversion unit are explicit; refunds are treated transparently; experiment unit and hypotheses are stated before testing; assignment/repeat-user risks are checked; effect and uncertainty are reported; descriptive ROAS is not called causal incremental return.

## 11. AI Mentor teaching contract
Teach event grain and join fan-out before campaign metrics. Use actual schema to demonstrate safe spend aggregation. Explain randomization unit, hypotheses, effect size, confidence interval and p-value with a small worked example. Ask learners to check assumptions before interpreting significance. Never fabricate results or recommend rollout based only on a p-value.

## 12. Interview and resume integrity
The learner must explain funnel grain, attribution, SQL aggregation, campaign economics, experiment design, uncertainty and decision memo. Do not claim causal marketing lift from descriptive attribution. Describe this as a simulated independent portfolio project.
