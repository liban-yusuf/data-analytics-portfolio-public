# Power BI practice cases | December 2026

Three new AI-assisted learning starters with synthetic datasets, independent SQLite controls and semantic-model definitions. They are **not completed Power BI dashboards, employer projects or deployed solutions**. The datasets and Python/SQL checks are ready; the learner must build and validate the reports in Power BI Desktop and explain the results.

| Case | Business question | Skills to demonstrate |
|---|---|---|
| [01 — Retail pricing & sales](01-retail-pricing/) | Is revenue changing because of volume, price or mix? | Star schema, DAX, price/volume, margin and reconciliation |
| [02 — Marketing performance](02-marketing-performance/) | Which channels generate conversions at an efficient attributed cost? | GA4-style KPIs, paid ROAS/CAC, funnel and experiment interpretation |
| [03 — Staffing & operations](03-staffing-operations/) | Which units or shifts have gaps between planned capacity and actual demand? | Operational KPI reporting, variance analysis, data quality |

## Verified findings and visual evidence

- [Retail pricing: volume, price-mix and profit bridge](01-retail-pricing/CASE-FINDINGS.md)
- [Marketing: paid channel efficiency and experiment uncertainty](02-marketing-performance/CASE-FINDINGS.md)
- [Staffing: coverage, overtime and adverse scenario](03-staffing-operations/CASE-FINDINGS.md)

For reproducible Python/SQLite chart previews: install `powerbi/cases/requirements.txt` and run `python3 powerbi/cases/analyze_cases.py`. These images are not Power BI screenshots.

## How to use
1. Run `python3 powerbi/cases/validate_cases.py` from the repository root to independently load the CSVs into SQLite and check the reference totals and row integrity.
2. Import the relevant CSVs into a **new** Power BI Desktop report. Follow the case README for relationships, measures and report layout.
3. Optional: each case includes a self-contained TMDL-view model script. Use it **only in a new blank report** (it replaces the model). The scripts were generated from the datasets, not executed in Power BI Desktop yet. Validate all imported counts, relationships, DAX measures and formatting before using them. [Microsoft tutorial](https://learn.microsoft.com/en-us/power-bi/create-reports/tutorial-end-to-end-power-bi).
4. Save a real PBIX/project and screenshots only after the report works and reconciles to the reference. Write a short explanation in your own words and be ready to demonstrate it in an interview.

All data was fabricated for practice. No employer material or identifiable customer or employee records are included. Do not claim causal effects, commercial results, certification or deployment from these exercises.
