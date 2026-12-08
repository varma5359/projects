# DA-MP-05 — Marketing Campaign Performance and Experiment Analysis

**Level:** Intermediate–Advanced | **Tools:** SQL, Python, Pandas, Statistics, Power BI | **Effort:** 10–12 hours

## Scenario and objective
A fictional online service ran marketing campaigns and a small A/B test. Analyse campaign funnels and economics, then assess whether the experiment provides evidence of a conversion-rate difference. Separate descriptive reporting from statistical inference.

## Tasks
1. Load campaigns, exposures, sessions and orders into SQL; validate keys and relationships.
2. Define funnel grain: exposure → session → completed order.
3. Calculate exposures, sessions, completed orders, conversion, completed revenue, spend and ROAS by campaign/channel.
4. Prevent campaign-level spend from being duplicated in event-level joins.
5. Report refunds separately and define revenue treatment.
6. Export experiment data to Python; inspect conversion by variant.
7. State experiment unit, outcome, hypotheses and significance level before testing.
8. Calculate conversion rates, effect size and confidence interval or suitable two-proportion test.
9. Discuss repeat users, multiple exposures, cross-variant contamination, sample size and independence assumptions.
10. Build Power BI Campaign Overview, Funnel, Channel Economics and Experiment Summary pages.
11. Write a decision memo: supported conclusions, uncertainty and whether more data is needed.

## Guardrails
ROAS is an attributed descriptive ratio, not proof of causal return. A non-significant result does not prove equality. A significant result does not automatically prove business value. Check repeated users across variants. Channel differences are not causal evidence.

## Deliverables
SQL model/validation, reproducible Python notebook, Power BI dashboard, experiment memo, findings report and career reflection.