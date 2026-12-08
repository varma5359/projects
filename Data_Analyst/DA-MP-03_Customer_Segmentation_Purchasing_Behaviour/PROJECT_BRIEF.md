# DA-MP-03 — Customer Segmentation and Purchasing Behaviour

**Level:** Intermediate | **Tools:** Python, Jupyter, Pandas, NumPy, Matplotlib/Seaborn | **Effort:** 8–10 hours

## Scenario and objective
A direct-to-consumer retailer wants to understand purchasing behaviour and create useful customer groups for retention planning. Clean and explore profile/transaction data, calculate customer-level RFM features, define explainable segments and communicate limitations.

## Tasks
1. Load customer profiles and transactions; inspect shape, types and sample rows.
2. Check duplicate transaction IDs, missing keys, invalid dates, quantities, prices and discounts.
3. Join transactions to profiles; validate unmatched keys.
4. Use Completed transactions for primary purchase metrics; report Returned/Cancelled separately.
5. Calculate Net Sales = quantity × unit price × (1 − discount).
6. Choose and document a reference date.
7. Calculate Recency, Frequency and Monetary at customer grain.
8. Frequency is transaction-line count here, not distinct baskets, because no basket ID is supplied.
9. Define transparent RFM segment rules; document thresholds and rationale.
10. Profile segment size, spend, frequency and recency; visualise distributions.
11. Write three findings, two recommendations and limitations.

## Technical expectations
Use readable Pandas transformations and explanatory Markdown cells. Do not call rule-based segments machine-learning clusters. If using clustering, explain scaling, model selection and evaluation.

## Deliverables
Reproducible notebook, clean analysis outputs, RFM table, segment profiles, EDA charts, findings report and career reflection. Do not infer causation from descriptive comparisons.