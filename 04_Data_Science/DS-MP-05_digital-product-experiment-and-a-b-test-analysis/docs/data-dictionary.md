# Source dictionary

The customer master uses synthetic text customer_id, signup_timestamp in UTC, acquisition_channel, country_group and customer_type. Preserve leading zeros. Each subscription_id references a customer and plan with a start_timestamp and an exclusive end_timestamp. Empty ends denote active status. billing_frequency is monthly. Plan name, USD list_price and currency belong to one plan_id and effective_from through exclusive effective_to.

Use event_id for notifications and customer_id with invoice_id for the invoice ledger. event_timestamp is authoritative. received_at records arrival. Event type and posting status control the meaning of each unsigned USD amount. product_usage is keyed by usage_event_id. Visit quantity is a nonnegative count or unknown. Missing is distinct from an observed zero. See config/schemas for exact required fields, categories and allowed nulls.
