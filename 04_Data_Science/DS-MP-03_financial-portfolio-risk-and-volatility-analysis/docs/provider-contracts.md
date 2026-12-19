# Provider review


P1 supplies A and P2 supplies B/C. Simulate adjusted equity indices from Gaussian daily moves with a step shock, three C gaps and deliberate invalid rows. Reference exchange and currency must match. Prices must be positive. Exclude closed days and flag absolute moves above 15% for research review. Abort ambiguous keys and require at least 90% coverage per asset. Confirm the calendar covers the requested period before approving a new snapshot.


The market_prices mapping accepts session_date in day-first format. The revision adds volume. Inspect schema.json for mappings and review unknown columns. New feeds must meet the calendar and alias contracts before acceptance.
