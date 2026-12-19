# Production data contracts


The production system owns run, batch, machine and shift assignments. January 2025 UTC events cover simulated 12-hour shifts. Each run starts and inspects 24 units. Simulated first defects depend on line. Rework and scrap partition failures. The inspection system owns event IDs, run-local unit IDs, codes and two continuous measurements in mm. A has a simulated mean shift for defective observations. B is independent noise. Reference keys combine machine, line, product and permissible code. Only OK means conforming. Earliest inspection per run and unit wins with event ID tie break. Retests remain in inspection_events. Require complete first inspection coverage and exact production totals before release.


Inspection measurements outside 18?22 and 9?11 mm respectively are flagged using illustrative review ranges in quality_rules/inspection.json. These are simulation assumptions, not specification limits. Missing numeric observations stay missing. A run is assigned to one line and machine. Every unit count is a whole number. Each event clock uses UTC. The sensor reading key is reading_id. Its machine references reference_data. Temperature is the only supported sensor_name.
