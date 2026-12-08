# DA-MP-05 — Marketing Campaign Performance and Experiment Analysis

Tools: SQL, Python, Power BI. Evaluate campaign delivery and observed outcomes while distinguishing descriptive performance from causal evidence.

Included data: campaigns.csv (one row per campaign), exposures.csv (one row per user-campaign exposure), orders.csv (one row per attributed order).

Deliverables: SQL data model and validation queries; campaign-level performance table; Python experiment assessment; Power BI report; findings, recommendations and limitations.

Tasks: confirm table grain and join keys; aggregate exposures and orders to campaign grain before joining campaign spend; calculate spend, reach, clicks, conversions, revenue, CPA and ROAS; define experiment outcome and unit; calculate group sample sizes, conversion rates and uncertainty; explain whether the design supports causal interpretation.

Guardrails: joining raw exposure and order events can multiply spend. ROAS is descriptive unless attribution supports more. Do not claim causality without credible random assignment and outcome capture. Small samples require caution.
