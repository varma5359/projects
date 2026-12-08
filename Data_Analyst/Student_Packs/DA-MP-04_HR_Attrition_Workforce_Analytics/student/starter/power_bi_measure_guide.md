# Power BI measure planning guide

Create measures after importing and validating the employee table.

Suggested measures to define: Employee Records; Active Employees; Exited Employee Records; Exit Share of Snapshot; Average Tenure (Years); Average Satisfaction Score.

For every measure, document the business definition, DAX expression, denominator/filter context and one manual validation against a SQL or Excel summary. Label the metric **Exit Share of Snapshot**, not **Annual Attrition Rate**: this file does not contain the complete time-based population needed for a defensible annual rate.
