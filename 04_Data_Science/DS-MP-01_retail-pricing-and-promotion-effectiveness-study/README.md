# Northstar | Should category managers expand discounts?

Hold expansion. Across 40 stores, promoted Food days averaged 4.01 more units (95% CI 3.44 to 4.57) but USD 17.57 less gross margin (loss interval 15.85 to 19.30). Home gained 4.46 units (3.97 to 4.95) and lost USD 117.75 (107.99 to 127.50). Each estimate uses 2,240 product-store days. At 25% off, descriptive Home margin fell to USD 59.90 from 254.65 without discount across channels. Both bands merit scrutiny. Web has one location and cannot support store-level inference.

Use Python 3.13 in this folder with a fresh virtual environment. Run `python -m pip install -r requirements.txt`, `python main.py`, then `python -m pytest -q`. Open `jupyter lab notebooks` for the walkthrough. See outputs/validation.txt for the recorded test run. All data is fictional. Use only synthetic inputs. Keep raw snapshots for audit and use a new directory for corrections.

### Evidence and decisions
Open reports/margin.png, then compare segments.csv (baseline volumes and ratio of total margin to revenue), data/processed/weekly.csv (summed demand), clusters.csv and seasons.csv. Filter the notebook before computing contrasts. For each product, location and season subtract mean ordinary-day response from mean scheduled response. Average matched differences within location, then equally across locations. The two-sided one-sample t interval on location differences assumes independent stores and roughly symmetric differences. Inspect skew and pair counts in effects.csv. Below three stores or at zero variance withhold inference. Multiple exploratory tests, shared holidays, selection and stock availability preclude causal or elasticity claims.

The sponsor requested a holiday exclusion check. Filter flagged dates after aggregation, preserving effects.csv. In no_holiday.csv the 2,160 remaining store days per category yield losses of USD 17.36 and 115.60. The panel test checks the revised exposure window. This does not resolve unobserved selection.

### Experiment memo
At weekly review the category director should authorize a four-week pilot only after Finance verifies costs and operations confirms stock. Randomize stores within cluster to 10% Food discount or regular price. Test whether gross margin per store-day improves. Monitor stockouts, basket margin and returns. With 20 independent stores per arm, two-sided 5% significance and 80% power, approximate detectable difference is 2.8 times the store SD times sqrt(2/20), about 0.89 SD. Estimate SD from pre-period store means and recruit more stores for smaller targets. Expand only if the lower margin bound exceeds zero without guardrail deterioration. Can neighboring stores share shoppers?

### Source dictionary and quality gates
Seed 17 generates eight Monday-start weeks from 6 Jan 2025. Two transaction rows split each Poisson daily count. Means depend on product-location baseline, holiday, season and a simulated discount response. Source headers map directly. All fields required. quality.csv records counts. Reject the batch for duplicates, missing dimensions, invalid sales or overlapping campaigns. Daily grain is unique product/store/channel/date. Reconcile all amount sums to half a cent.

- sales uses integer transaction_id, ISO date referencing calendar, product_id referencing products, store_id S01-S40 (Central then Outer halves) or W, channel Store/Web. Units are nonnegative integers. Positive unit_price and nonnegative unit_cost are USD per item. Gross is units times price. Line discount_amount lies between zero and gross. Net_sales is the remainder. Margin subtracts extended cost. Realized discount divides discount by gross, undefined for zero gross.
- products uses text product_id, category Food/Home, brand_tier Value/Premium, ISO launch_date and binary active_flag. Both products are active throughout.
- promotions uses integer promotion_id, matching sales keys and inclusive ISO start_date/end_date. Sale is the promotion_type. planned_discount_pct is a fraction in [0,1]. No match means ordinary day.
- calendar uses ISO date, integer ISO week, month and quarter, binary holiday_flag (14th), season Early/Late split after four weeks.
