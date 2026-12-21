# Staffing & operations — findings

![SQL-based analysis preview, not Power BI](analysis_preview.png)

**Scope:** 1,092 synthetic unit/day/shift summaries. Actual hours 36,052 vs required 32,852 (109.74% coverage), planned 34,990; 2,368 overtime hours and 1,306 absence hours.

## Decision brief
- The original data is excessively optimistic: zero of 1,092 rows have actual hours below required. Aggregate surplus is 3,200 hours. Day shifts account for 820 overtime hours, evening and night 774 each.
- This is a weakness of the learning dataset, not evidence that an employer has no staffing gaps.
- To test the undercoverage calculation, the analysis copies source rows to a separate SQLite table and simulates two independent shortfalls (7 and 3 hours). The automated check identifies exactly two shortfall rows, 10 unmet hours, and still reconciles planned − absent + overtime to actual. The baseline is unchanged.

**Recommendation:** review planned coverage and overtime by comparable unit/date/shift. Evaluate minimum staffing requirements, service mix and actual demand before changing staffing. Never infer individual productivity or care quality from aggregate task units.

## Calculation and controls
Coverage = sum(actual) / sum(required). Net hours = actual − required; unmet hours = sum(max(required − actual, 0)), so surplus on one shift never hides another shift's shortfall. Absence rate uses planned hours; overtime share uses actual hours. Evidence: [shift results](shift_results.csv), [unit and shift results](unit_shift_results.csv), [separate stress test](scenario_test.csv).

## Desktop acceptance
Verify baseline totals and coverage by shift. Add a distinct undercovered-shift count and unmet-hours sum; verify them against a separate imported or recreated test fixture before considering the measures complete. Keep the scenario visibly separated from the baseline.

**Limitation:** synthetic aggregate hours do not reflect Norwegian labor scheduling, skill mix, legal requirements, patient information or safety outcomes.
