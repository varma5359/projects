# Direct mapping and null policy

Use the exact headers in data/raw/data_dictionary.csv. All dates are ISO calendar dates. The encounter link is many-to-one from discharges before duplicate exclusion. Each encounter has one facility. Elapsed stay is discharge minus admission in whole positive days. The processed extract removes dates and person and encounter keys after selection. Stay bands split at five days. Burden bands use zero, one to two and three or more, with a separate unknown level.
