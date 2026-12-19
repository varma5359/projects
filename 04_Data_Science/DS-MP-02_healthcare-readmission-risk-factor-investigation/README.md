# Lakeshore | Audit of observed 30-day returns

Operations should first audit follow-up completeness across facilities and burden groups. Of 1,099 eligible index patients, 117 lacked complete observation. Among 982 observed patients, 141 had an unplanned inpatient return within days 1-30 (14.36%, Wilson 95% interval 12.30-16.69%). These are simulated retrospective associations. Never use this exercise for individual care, diagnosis or treatment.

Use Python 3.13 in this folder with a fresh virtual environment. Run `python -m pip install -r requirements.txt`, `python main.py`, then `python -m pytest -q`. Open `jupyter lab notebooks` for the walkthrough. See outputs/validation.txt for the recorded test run. All data is fictional. Use only synthetic inputs. Keep raw snapshots for audit and use a new directory for corrections.

### Protocol and privacy
Seed 29 simulates 1,200 adult keys, repeat encounters for every fifth key, positive Poisson-based stays and a binary return label whose probability depends on prior admissions, stay and condition count. Follow-up loss also depends on burden. No real people, text notes or direct identifiers. The outcome is a supplied synthetic label independent of later generated episode dates. All dates in the generated extract are in scope.

Use data/raw/data_dictionary.csv for direct field types and null rules. discharges has one row per encounter_id, encounter_facility maps that key to one facility_id, and facility describes each site. All 1,441 rows link. Reject both duplicate rows and inconsistent stays. Exclude transfers and deaths, sort eligible discharges by date then ID, take the first per person and only then require complete follow-up. Never substitute a later encounter. See reports/flow.csv for the transition from episodes to people. Missing comorbidity is unknown, never zero.

### Demonstration and interpretation
Inspect missingness.csv by site and flags.csv before rates.png. Denominators below 20 are suppressed. rates.csv compares levels with the first visible group via absolute proportion differences and two-sided Fisher tests. Treat these as exploratory comparisons of independent people with no multiplicity correction. Unknown burden remains visible. Shared facility effects may widen uncertainty.

The adjusted analysis excludes 66 missing counts. Logistic regression uses L2 regularization (C=1), reference ages 18-44 and Home, and linear log odds for counts. Among 916 people, adjusted odds per extra condition were 1.53 times as high (95% person bootstrap interval 1.28-1.79, 200 draws). Standardized design condition number 1.96 suggests limited collinearity. Five stratified folds gave aggregate Brier loss 0.1153 versus 0.1194 for training prevalence. This small difference does not establish calibration, external validity or causation. No individual predictions are published.

### Change request and handover
For monthly quality review, operations requested Home-only results on existing index patients. No new fields or reselection. home_only.csv preserves 108/774 (13.95%, 11.69-16.57%) alongside overall.csv. The selection test checks a smaller denominator. The audit recommendation holds. The network data owner should confirm capture of outside returns and investigate unknown counts before sign-off. Reconsider subgroup comparisons if linked follow-up changes the estimates. Unmeasured severity, coding error, selective missingness and small groups limit interpretation.
