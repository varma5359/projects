# Apex | First-pass quality review

At daily sign-off, ask engineering to verify inspection consistency on line L3. The revised snapshot shows 90 first defects in 384 units there versus 36/384 on L1. A new machine, product mix and inspection differences confound the comparison. Preserve the counts and review the evidence before considering any intervention.

### Source and measurement protocol
The production system owns run, batch, machine and shift assignments. January 2025 UTC events cover simulated 12-hour shifts. Each run starts and inspects 24 units. Simulated first defects depend on line. Rework and scrap partition failures. The inspection system owns event IDs, run-local unit IDs, codes and two continuous measurements in mm. A has a simulated mean shift for defective observations. B is independent noise. Reference keys combine machine, line, product and permissible code. Only OK means conforming. Earliest inspection per run and unit wins with event ID tie break. Retests remain in inspection_events. Require complete first inspection coverage and exact production totals before release.

The sensor system sends three readings during the first UTC hour. Convert F to C with (F-32) x 5/9. Flag values outside the machine's reference interval and keep them. Unknown units go to quarantine. All-null samples indicate outage, absent windows mean unknown, and no production implies no applicable window. No imputation. received_at is an added ingestion clock for both event feeds. Rebuild by event time for delays above two hours. Conflicting IDs quarantine all distinct versions. An exact repeat has its own replay record.

### Metrics and hypothesis register
FPY, defect rate and rework divide first passes, failed units and reworked units respectively by inspected units. Scrap divides scrapped by started. Zero denominators are undefined. Review variation.png and pareto.csv by dimension. Contrast defective minus conforming means within runs of at least 20 units containing both groups. The paired t intervals assume approximately independent runs and symmetric differences. Repeated machines may understate uncertainty.

| Hypothesis | Evidence and confidence | Alternative and controlled check |
|---|---|---|
| Measurement A differs with first failures | 45 runs, +0.324 mm, 95% CI 0.251 to 0.396. Moderate association. B spans zero. | Inspectors may use A for classification. Blind a second gauge team to outcome and randomize measurement order within matched lots. |
| Outage windows bias comparisons | 9/72 defects versus 181/1080 outside. Low confidence with three outages. | Shift timing could explain it. Run redundant logging over randomized matched shifts and compare capture completeness. |

No capability claim or automatic control. The plant quality manager must confirm gauge repeatability and tolerances before a controlled trial. The revised export renames machine_id to equipment_code on sensors, adds L3 in Fahrenheit and includes 96 late inspections. reports/change.csv confirms unchanged L1/L2 totals. The replay test verifies restored counts, temperature extremes and outage flags.

### Reproduction and review

Use Python 3.13 in this folder with a fresh virtual environment. Run `python -m pip install -r requirements.txt`, `python main.py`, then `python -m pytest -q`. Open `jupyter lab notebooks` for the walkthrough. See outputs/validation.txt for the recorded test run. All data is fictional. Use only synthetic inputs. Keep raw snapshots for audit and use a new directory for corrections.

main.py creates seed 42 CSV snapshots only if absent. The data/raw/baseline and data/raw/revision snapshots are full replacements. Never concatenate the two. For another snapshot call the run function in src/pipeline.py with the raw snapshot directory, the config directory and a fresh output root. Use the same root for subsequent batches in order. Commit reviewed config changes with a version bump. Source contracts in the config directory extend the field dictionary in section 5 of PROJECT_BRIEF.md. File stems identify feeds. Each key list sets the grain. Fields are required trimmed text unless classified as numbers or UTC dates, or explicitly nullable. Blank, NA, NULL and N/A denote missing. UTF-8 CSV uses commas. Preserve identifier zeros. Aliases follow case and punctuation normalization.

Read reports/change.csv then the batch manifest, schema mappings, profile, reconciliation, duplicates and quarantine across logs/, reports/ and data/quarantine/. File modification times proxy arrival. Hashes of configuration and source bytes define a batch. Each source retains original payload, source record number (header is 1) and batch ID. Exact payload replays are counted separately. Input must equal accepted plus rejected plus replayed for each source. Schema snapshots compare against the last successful submission. Review additions before using them. Unknown fields remain in raw payloads. Only consume batches marked accepted. On failure inspect the error, repair the upstream export or contract, then rerun a complete snapshot. No incremental state or concurrent writers. Tests replay the revised snapshot twice and compare every analytical frame.


### Navigation

Run the numbered notebooks in order after the workflow. outputs/batches.json maps each snapshot to its content ID. logs holds the manifest and event log, reports holds schema changes, profiles, counts and charts, data/processed holds accepted sources, data/quarantine holds rejects and replays, and outputs holds analytical tables. The data/sample folder is a small linked extract for inspection. See docs for the field and decision rules. Run tests from this directory with python -m pytest.
