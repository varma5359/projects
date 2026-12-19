# Sensor unit registry

The sensor system sends three readings during the first UTC hour. Convert F to C with (F-32) x 5/9. Flag values outside the machine's reference interval and keep them. Unknown units go to quarantine. All-null samples indicate outage, absent windows mean unknown, and no production implies no applicable window. No imputation. received_at is an added ingestion clock for both event feeds. Rebuild by event time for delays above two hours. Conflicting IDs quarantine all distinct versions. An exact repeat has its own replay record.


The registry in config/units/temperature.json stores scale followed by offset. The accepted reading retains the raw unit, raw value and derived temperature_c.
