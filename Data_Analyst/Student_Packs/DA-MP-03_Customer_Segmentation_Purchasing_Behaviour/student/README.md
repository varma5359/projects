# DA-MP-03 — Customer Segmentation and Purchasing Behaviour

**Primary tools:** Python, Pandas, Matplotlib  
**Goal:** Build interpretable customer behaviour features and propose useful segments.

## Business situation
A retail business has customer profiles and transaction history but does not know which customer groups have different purchasing patterns. The team wants an evidence-based segmentation exercise that can guide retention and engagement planning.

## Included data
- `data/customers.csv`: one row per customer.
- `data/transactions.csv`: one row per transaction line.

## Required deliverables
1. Reproducible Python notebook or script.
2. Data-quality report and documented cleaning decisions.
3. Customer-level feature table with recency, frequency and monetary measures.
4. A segmentation approach with a clear explanation of thresholds or method.
5. Visual comparison of segments.
6. Business recommendations and limitations.

## Tasks
- Inspect data types, missing values, duplicates and date ranges.
- Confirm transaction grain before aggregating.
- Define a reference date and calculate recency consistently.
- Aggregate transaction lines to customer level.
- Build RFM features and inspect their distributions.
- Define segments using transparent rules first; optionally compare a clustering method only if you can explain it.
- Describe the size, value and behaviour of each segment.

## Guardrails
- The data is synthetic and small. Do not claim the segments represent a real population.
- A transaction row is not automatically a unique shopping basket; no basket ID is provided.
- Do not interpret association as causation.
- Document the reference date and the treatment of refunds or cancelled transactions.
