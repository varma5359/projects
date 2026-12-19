# Index protocol


Seed 29 simulates 1,200 adult keys, repeat encounters for every fifth key, positive Poisson-based stays and a binary return label whose probability depends on prior admissions, stay and condition count. Follow-up loss also depends on burden. No real people, text notes or direct identifiers. The outcome is a supplied synthetic label independent of later generated episode dates. All dates in the generated extract are in scope.

Use data/raw/data_dictionary.csv for direct field types and null rules. discharges has one row per encounter_id, encounter_facility maps that key to one facility_id, and facility describes each site. All 1,441 rows link. Reject both duplicate rows and inconsistent stays. Exclude transfers and deaths, sort eligible discharges by date then ID, take the first per person and only then require complete follow-up. Never substitute a later encounter. See reports/flow.csv for the transition from episodes to people. Missing comorbidity is unknown, never zero.
