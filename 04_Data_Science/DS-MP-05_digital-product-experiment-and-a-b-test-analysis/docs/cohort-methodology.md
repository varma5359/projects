# Observation window


Generate 30 synthetic signups each month from January through June 2025. Geometric durations vary by channel, with a subset restarting after a gap. UTC event time assigns months. The exclusive close is 1 July. Only mature cohorts enter a fixed window. The first observed month is age zero. Each signup contributes a row for every completed month even after cancellation. Retention is the share of original signups with a successful positive collection that month, including returns to payment. Renewals are further monthly payments. Repeat means paying in at least two distinct months. A cancelled subscription ends at its explicit exclusive end time. Reactivation starts a subsequent nonoverlapping period. Missing usage never means zero visits.



See segments.csv for mean intervals assuming independent customers and at least 20 observations per channel, net median and 90th percentile, and cost, refund, two-month and paid-only sensitivity. Raising cost to 45% narrows the difference to USD 4.92. Results are descriptive and right-censored. No future CLV forecast or individual targeting.
