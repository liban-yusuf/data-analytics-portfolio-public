# Staffing & operations analytics
**Status:** verified synthetic data and SQL control; TMDL and report design prepared, not yet tested in Desktop.

## Business question
Which units and shifts have mismatches between required, planned and actual hours? The CSV contains 1,092 synthetic day × unit × shift summaries over 91 days. It contains no personal information or actual workplace records.

## Model
DimUnit[UnitID] and DimDate[Date] filter FactStaffing 1:*. The row grain is aggregate shift reporting, not an employee. Actual hours reconcile to planned hours minus absence plus overtime. Coverage = actual / required hours; absence rate = absence / planned; overtime share = overtime / actual. Use ratio of sums rather than averaging percentages.

## Report tasks
- KPI cards: coverage, absence rate, overtime share, actual/required, completion rate.
- Monthly planned/required/actual trend. Matrix unit × shift: coverage gap; filter by dates, unit and shift.
- Investigate undercoverage and overtime by unit and propose what additional context is needed.
- Do not use completed task units as a healthcare outcome or infer the causes of absence.

Read the included SQL and run the shared validator. All numbers are fabricated; no municipality, employer or patient records were used. The model script is optional and must be applied to a NEW blank Power BI report only.
