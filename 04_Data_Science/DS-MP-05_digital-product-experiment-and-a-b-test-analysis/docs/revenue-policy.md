# Posted collections and revisions

One USD plan version must cover each start in a half-open interval. Billing uses a customer plus invoice within which one invoice and at most one collection are allowed. Payments count gross. Invoices and failed charges add no cash. Positive refund, chargeback and credit magnitudes reduce net in their event month, possibly below zero for that month. Reversals above collected value hold the invoice. Conflicting event IDs are quarantined. This measures accepted collections only. No accrual recognition, tax or discounts. A missing accepted ledger entry means zero recorded collections under the full-export assumption. Missing amounts are rejected. Review withheld events before interpreting totals. Contribution subtracts 30% of gross as variable cost. No acquisition cost or future value is modeled.


The revision uses client_id, comma decimals without thousands separators, and credit_note. The extra received_at clock identifies late notifications. The February refund of USD 12 arrived in April. Together with a USD 4 credit it lowered January signups' age-one net from 590 to 574 while retaining 23/30 payers. The workflow verifies only one cohort-month changed. Confirm accepted event counts with the billing owner (987 of 991 revised notifications, three rejected and one replay). All 469 usage events remain, including missing quantities.


Incoming amounts accept dot or comma as a decimal point with up to two digits and no grouping separators. Treat payments before issue as exceptions and hold their invoice. Finance reviews excluded events before using observed balances.
