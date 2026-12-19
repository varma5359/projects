# Statistical decisions


Inspect missingness.csv by site and flags.csv before rates.png. Denominators below 20 are suppressed. rates.csv compares levels with the first visible group via absolute proportion differences and two-sided Fisher tests. Treat these as exploratory comparisons of independent people with no multiplicity correction. Unknown burden remains visible. Shared facility effects may widen uncertainty.

The adjusted analysis excludes 66 missing counts. Logistic regression uses L2 regularization (C=1), reference ages 18-44 and Home, and linear log odds for counts. Among 916 people, adjusted odds per extra condition were 1.53 times as high (95% person bootstrap interval 1.28-1.79, 200 draws). Standardized design condition number 1.96 suggests limited collinearity. Five stratified folds gave aggregate Brier loss 0.1153 versus 0.1194 for training prevalence. This small difference does not establish calibration, external validity or causation. No individual predictions are published.

### Change request and handover
For monthly quality review, operations requested Home-only results on existing index patients. No new fields or reselection. home_only.csv preserves 108/774 (13.95%, 11.69-16.57%) alongside overall.csv. The selection test checks a smaller denominator. The audit recommendation holds. The network data owner should confirm capture of outside returns and investigate unknown counts before sign-off. Reconsider subgroup comparisons if linked follow-up changes the estimates. Unmeasured severity, coding error, selective missingness and small groups limit interpretation.
