# BA-MP-03 — SaaS Product KPI and Feature Prioritization
## Client Assignment Document | Intermediate

**Fictional client:** CloudDesk Workflow Software  
**Department:** Product Management and Customer Success  
**Your role:** Junior Product Business Analyst  
**Core stack:** Excel, SQL, Power BI, KPI trees, funnel/cohort analysis, BRD/FRD, user stories, MoSCoW and RICE.  
**Additional skill:** Jira + Confluence for product backlog, decision history and requirements traceability.  
**Guided learning:** 10–14 hours. **Data:** Synthetic product events and subscriptions.

## 1. Client situation and request

CloudDesk sells subscription workflow software to small and medium-sized businesses. Sales, Customer Success and Support send feature requests to Product. Priorities are often selected by the loudest customer or most recent escalation. Leadership also receives reports labelled Active Users and Retention, but teams use different definitions.

The Product Director asks:

> "Help us understand where users drop out of the product journey, which behaviours are associated with continued use, and which proposed features deserve investigation first. We need clear metric definitions and a backlog that explains why each feature is being considered."

You must distinguish observed patterns from causal claims. You are not being asked to prove that a feature will increase revenue.

## 2. Business objectives and questions

- Establish a shared product KPI dictionary.
- Understand activation and key workflow adoption.
- Identify funnel drop-offs and retention patterns.
- Compare feedback themes with usage evidence.
- Prioritize candidate features transparently.
- Convert selected opportunities into testable requirements.

Questions:
1. What event represents a meaningful first-value moment?
2. What share of eligible new accounts reaches activation?
3. At which funnel step do users stop progressing?
4. How does retention differ by signup cohort or plan?
5. Which feature themes are requested, and by which segments?
6. Which opportunities score highly on impact, confidence and effort?
7. What evidence is missing before a roadmap commitment?

## 3. Stakeholders and discovery

| Stakeholder | Discovery focus |
|---|---|
| Product Director | Quarter objective and prioritization constraints |
| Product Manager | Feature problem, intended user outcome and scope |
| Customer Success | Behaviours indicating customer value |
| Support Lead | Repeat issue categories and severity |
| Sales Lead | Prospect requests vs active-customer requests |
| Data Analyst | Event definitions and identifier quality |
| Engineering Lead | Feasibility, dependencies and effort |

Record conflicting views. Do not select a preferred interpretation without evidence.

## 4. Scope and exclusions

**In scope:** event definitions, account/user grain, activation funnel, retention/cohort analysis, feedback categorization, KPI dictionary, opportunity prioritization, requirements and acceptance criteria.

**Out of scope:** predictive churn ML, live instrumentation, financial forecasting, automatic roadmap decisions, unsupported A/B test claims and production deployment.

## 5. Data model and grain

Use synthetic data and map actual supplied columns to the proposed logical model. These are example data contracts, not claims about a particular file.

- **accounts:** one row per account; account_id, created_at, plan_type, industry_group, account_size_band, region, account_status.
- **users:** one row per user; user_id, account_id, joined_at, role_group, is_account_admin.
- **product_events:** one row per tracked event; event_id, user_id, account_id, event_name, event_timestamp, session_id, platform.
- **subscriptions:** one row per subscription period; subscription_id, account_id, plan_type, start_date, end_date, subscription_status.
- **feedback:** one row per feedback item; feedback_id, account_id, submitted_at, source_channel, theme, severity.

Document primary keys, relationships, null handling, timezones and fields unavailable in the source.

## 6. KPI definitions

- **New accounts:** distinct account_id created in the selected period.
- **Activated account:** account meeting the agreed activation-event rule within a stated window after creation.
- **Activation rate:** activated eligible accounts divided by eligible new accounts in that cohort.
- **Funnel conversion:** distinct eligible accounts reaching step N divided by distinct eligible accounts entering step 1.
- **Weekly active account:** distinct accounts with at least one qualifying meaningful event in a calendar week.
- **Retention:** accounts in a signup cohort performing a qualifying event in a later period divided by eligible accounts in that cohort. State classic or rolling retention.
- **Feature request frequency:** feedback items mapped to a theme; do not call this unique customer count unless deduplicated.
- **RICE:** (Reach × Impact × Confidence) ÷ Effort. Define scales and measurement period.

Do not use page views as meaningful activity unless Product confirms it. Do not compare cohorts with unequal observation windows as if they were equivalent.

## 7. Functional and quality requirements

- FR-01: Maintain an event catalogue with event name, trigger, properties and business meaning.
- FR-02: Define account-level and user-level metrics separately.
- FR-03: Provide funnel analysis for the agreed activation journey.
- FR-04: Provide cohort retention by signup period and selected segment.
- FR-05: Link feedback themes to segments where data supports it.
- FR-06: Maintain feature opportunities with problem statement and evidence.
- FR-07: Score opportunities using agreed RICE or MoSCoW rules.
- FR-08: Record assumptions, evidence gaps and dependencies.
- FR-09: Convert selected opportunities into stories and acceptance criteria.
- FR-10: Preserve the source and definition behind every KPI.

Metrics need an owner, definition and refresh period. Pseudonymize account/user identifiers. Dashboard filters must not silently change denominators. Backlog decisions must be auditable.

## 8. Required analysis

1. Event quality: missing IDs, duplicates, unknown events and timestamp issues.
2. Activation funnel: define steps and conversion denominators.
3. Cohort analysis: define cohort period and observation window.
4. Segment comparison: plan, industry, account size or platform where supported.
5. Feedback analysis: distinguish theme frequency from severity.
6. Opportunity assessment: problem, segment, evidence, reach, impact, confidence, effort and dependencies.

Use SQL for reproducible aggregations, Excel for review/scoring and Power BI for a concise product insights view. Include metric definitions and date filters in the dashboard specification.

## 9. Prioritization method

For each feature candidate, record opportunity ID, problem statement, affected segment, evidence/source, expected user outcome, Reach estimate and period, Impact rationale, Confidence and evidence quality, Effort estimate with engineering input, RICE score, dependencies and unresolved questions.

RICE is a decision aid, not an automatic truth. Do not compare scores built with different scales. MoSCoW can clarify release scope but does not replace evidence.

## 10. Jira + Confluence additional skill

Create a Jira epic for the selected product problem. Add stories for user outcomes, tasks for analytics/instrumentation dependencies and defects for data-quality issues. Keep the opportunity backlog separate from committed sprint work. Use Confluence for metric definitions, event taxonomy, discovery notes and prioritization decisions.

Each story links to an opportunity ID, requirement ID and acceptance test. A high RICE score does not automatically approve a feature. Treat these tools as supporting until covered in TechPhile day-wise notes.

## 11. Required client artefacts

1. Product discovery brief and stakeholder register.
2. Event taxonomy and data dictionary.
3. KPI tree and metric dictionary.
4. SQL analysis scripts and Excel scoring workbook.
5. Funnel and cohort analysis.
6. Power BI product insights dashboard specification/reference.
7. Feedback theme catalogue.
8. Feature opportunity backlog with RICE/MoSCoW rationale.
9. BRD/FRD for one selected feature.
10. User stories, acceptance criteria and RTM.
11. UAT scenarios, assumptions/risks and recommendation memo.

## 12. Reference project structure

    BA-MP-03_SaaS_Product_Insights/
    ├── README.md
    ├── project.json
    ├── client/
    │   ├── product_context.md
    │   ├── stakeholder_brief.md
    │   └── source_schema.md
    ├── documentation/
    │   ├── 01_discovery_and_objectives.md
    │   ├── 02_event_taxonomy.md
    │   ├── 03_data_dictionary.md
    │   ├── 04_kpi_tree_and_metric_definitions.md
    │   ├── 05_activation_and_retention_rules.md
    │   ├── 06_feature_requirements_brd_frd.md
    │   ├── 07_assumptions_and_decisions.md
    │   └── 08_client_recommendation.md
    ├── analysis/
    │   ├── sql/
    │   ├── excel/
    │   └── findings.md
    ├── dashboard/
    │   ├── dashboard_specification.md
    │   └── power_bi/
    ├── backlog/
    │   ├── opportunity_backlog.csv
    │   ├── user_stories.md
    │   └── jira_traceability.csv
    ├── uat/
    │   ├── uat_plan.md
    │   └── scenarios.csv
    └── mentor/
        ├── learning_path.json
        ├── module_map.json
        └── mentor_instructions.md

Explain each file's purpose; do not include empty placeholder folders.

## 13. Delivery workflow

1. Understand product goals and stakeholder expectations.
2. Agree account, user and event grain.
3. Inspect event names and data quality.
4. Define activation and meaningful-use rules with Product.
5. Build SQL funnel and cohort analyses.
6. Validate denominators and cohort observation windows.
7. Build KPI tree and dashboard specification.
8. Categorize feedback and create opportunity statements.
9. Score opportunities and record evidence gaps.
10. Select one opportunity for detailed BRD/FRD and stories.
11. Link Jira issues and Confluence decision records.
12. Prepare UAT and recommendation memo with limitations.

## 14. Validation and edge cases

Check duplicate event delivery, users belonging to multiple accounts, account merges, trial-to-paid transitions, cancellations, late-arriving events, timezone boundaries, incomplete cohorts and event renames. Document exclusions and reconcile dashboard metrics to SQL definitions.

## 15. AI Mentor module plan

| Module | Mentor teaching focus | Artefacts |
|---|---|---|
| 1. Product context | SaaS model, stakeholders and goals | Client brief |
| 2. Product data | Accounts vs users vs events | Schema, data dictionary |
| 3. KPI design | KPI tree, activation and retention | KPI dictionary |
| 4. Product analytics | Funnels, cohorts and segments | SQL, Excel |
| 5. Visualization | Dashboard and filter behaviour | Power BI spec |
| 6. Prioritization | Problem statements, feedback, RICE and MoSCoW | Opportunity backlog |
| 7. Requirements | BRD/FRD, stories and acceptance criteria | Requirements |
| 8. Agile tools | Jira backlog and Confluence knowledge base | Jira mapping |
| 9. UAT and recommendation | Testable outcomes, risks and roadmap advice | UAT, memo |

Mentor teaches definitions before calculations, then business interpretation and limitations. It must not fabricate findings or imply a feature caused an outcome.

## 16. Learner outcome

Explain how product goals become measurable KPIs, how event data supports funnel/cohort analysis, how opportunities are evaluated and how selected opportunities become traceable requirements and testable stories.

**Portfolio wording:** "Created a simulated SaaS product analytics and prioritization case using SQL, Excel and Power BI, including event definitions, KPI tree, funnel/cohort analysis, RICE-based opportunity assessment and traceable feature requirements."

Fictional product case only. No actual CloudDesk metrics or commercial growth results are claimed.

## 1. Experience-level implementation pathway (0–3 years)

### 0–1 years — build the core assignment
Work through the existing discovery and analysis tasks in sequence. Identify the stakeholders, document the current process and pain points, clarify definitions and assumptions, and produce the required business requirements, process artefacts, user stories and acceptance criteria. Keep recommendations traceable to evidence gathered in the scenario.

### 1–2 years — deliver independently and validate end to end
Maintain requirement IDs and traceability from stakeholder need to process/design artefact, functional requirement, user story, test case and UAT outcome. Facilitate structured reviews, resolve conflicting definitions, analyse exceptions and document change impacts. Validate KPI logic and process outcomes with representative examples.

### 2–3 years — strengthen governance and delivery readiness
Within the existing scope, improve decision logs, ownership, risk/control analysis, privacy, change governance, stakeholder sign-off and operational handover. Make requirements testable and measurable, surface unresolved assumptions, and document trade-offs. Do not add new business capabilities or make optional tools mandatory.

### Technology tier rule
- **Core:** analysis methods and tools explicitly identified as primary, required or mandatory in this brief.
- **Supporting:** tools already named for collaboration, diagrams, documentation, validation or delivery tracking.
- **Optional stretch:** any explicitly optional or advanced method/tool; it is not required to complete the core assignment.
- No additional framework or platform is introduced by this guidance. Record any unspecified implementation choice as an assumption for stakeholder confirmation.
