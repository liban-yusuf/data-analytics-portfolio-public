# Liban Yusuf | Data Analytics & Business Intelligence

**Oslo, Norway · SQL · Python · Power BI · Excel · Business analysis**

I combine a bachelor's degree in Marketing and Sales Management with experience in commercial and digital analytics. My focus is on reliable KPI reporting, data quality and turning analysis into decisions.

[LinkedIn](https://www.linkedin.com/in/liban-yusuf-89b5a319b/) · [Portfolio guide](PORTFOLIO-GUIDE.md) · [Skills and project status](SKILLS.md) · [Development timeline](PROGRESS.md)

[![Portfolio checks](https://github.com/liban-yusuf/data-analytics-portfolio-public/actions/workflows/verify.yml/badge.svg)](https://github.com/liban-yusuf/data-analytics-portfolio-public/actions/workflows/verify.yml)

## Start here: three business cases

Each case uses synthetic data, documented KPI definitions, independent SQL checks, reproducible Python visuals and recommendations. These AI-assisted learning cases are not actual employer performance.

| Case | Business question | Validated finding |
| --- | --- | --- |
| [Retail pricing and sales](powerbi/cases/01-retail-pricing/CASE-FINDINGS.md) | Is sales growth profitable? | 1,500 fictional orders; October–November revenue increased NOK 1,747, while gross profit fell NOK 437. |
| [Marketing performance](powerbi/cases/02-marketing-performance/CASE-FINDINGS.md) | Which campaigns deliver value? | Paid ROAS 5.48x; the A/B difference is inconclusive (p = 0.216). |
| [Staffing and operations](powerbi/cases/03-staffing-operations/CASE-FINDINGS.md) | Can we meet demand with available staffing? | Baseline coverage is 109.74%; a separate adverse scenario reveals 10 unmet hours. |

<img src="powerbi/cases/01-retail-pricing/analysis_preview.png" width="730" alt="Retail case: reproducible SQL-based analysis, rendered in Python, not a Power BI screenshot">

*Retail case preview — synthetic data, independently checked calculations, Python visualisation. Power BI Desktop model refresh and DAX checks passed; the image shown is still a Python preview.*

[**Power BI Desktop projects and actual DAX verification**](powerbi/desktop-models/README.md) · [Case index, SQL checks and synthetic data](powerbi/cases/README.md)

## Technical portfolio

| Project | What it demonstrates |
| --- | --- |
| [Sales Revenue Analysis](https://github.com/liban-yusuf/Sales-Revenue-Analysis) | Relational SQL, CTEs, window functions, revenue and order KPIs |
| [Customer Sales Analysis](https://github.com/liban-yusuf/Customer-Sales-Analysis) | Customer segmentation, retention logic, complete customer coverage and SQL checks |
| [Marketing Analytics Portfolio](https://github.com/liban-yusuf/Marketing-Analytics-Portfolio) | Campaign and organic-search reporting, weighted KPIs, commercial recommendations |
| [Bank Fraud Analysis](https://github.com/liban-yusuf/bank-fraud-analysis) | Synthetic transaction risk scoring, alert threshold evaluation, automated tests |
| [Fabric Bank Analytics — learning v2](https://github.com/liban-yusuf/microsoft-fabric-bank-analytics/tree/main/learning-v2) | 5,008 synthetic rows, explicit quarantine, SQL reconciliation and a proposed Fabric Lakehouse implementation; no live Fabric deployment |
| [Analytics mini-projects](https://github.com/liban-yusuf/analytics-mini-projects) | Focused SQL, Python, ETL and data validation exercises |

## Focused exercises in this repository

- [Customer cohorts](projects/customer-cohorts/README.md): retention with equal observation windows, distinguishing missing data from zero.
- [Data quality](projects/data-quality/README.md): invalid-record detection, duplicates, referential checks and tests.
- [Sales verification](python/README.md): independent reconciliation of synthetic transactions.
- [SQL Window Functions & KPI Trends](https://github.com/liban-yusuf/analytics-mini-projects/tree/main/sql-window-kpis): CTEs, LAG, running totals and month-on-month KPIs.
- [ETL Data Validation](https://github.com/liban-yusuf/analytics-mini-projects/tree/main/etl-data-validation): validation, explicit error reasons and reconciliation.
- [Fraud Threshold Evaluation](https://github.com/liban-yusuf/analytics-mini-projects/tree/main/fraud-threshold-evaluation): precision, recall and review workload.

## Reproduce the technical work

Python 3 is sufficient for the following exercises; no paid service or additional package is required.

```bash
python3 projects/customer-cohorts/cohorts.py
python3 projects/data-quality/check_data.py
python3 -m unittest discover -s projects/data-quality -p 'test_*.py' -v
python3 python/verify_sales.py
```

The deliberately faulty data-quality fixture is expected to fail if run separately. See [how to interpret it](projects/data-quality/README.md) and [workflow documentation](WORKFLOW.md).

## Evidence and status

- **SQL/Python**: runnable source, documented metrics, quality checks and automated tests.
- **Power BI / DAX / Power Query**: three native PBIP projects opened and refreshed in Power BI Desktop; DAX results and selected filter contexts reconciled to SQL controls. Final visual inspection and PBIX export remain pending.
- **Microsoft Fabric**: local reference implementation and design documentation; [Fabric learning case](https://github.com/liban-yusuf/microsoft-fabric-bank-analytics/tree/main/learning-v2) and [architecture plan](fabric/README.md). No live Fabric deployment is claimed.
- **Commercial & digital analytics**: GA4, GTM, SEO, Excel and KPI reporting.

The [original learning chapter (April–October 2026)](LEARNING-PATH.md) and [earlier marketing chapter](https://github.com/liban-yusuf/Marketing-Analytics-Portfolio) remain available; historical project files have not been deleted. Chapter and dataset dates are thematic, not upload dates or historical work outcomes.

All public practice datasets are synthetic. Internal employer data is confidential. Projects, draft reports and certifications are labelled according to their verified status.

*Business questions first. Traceable numbers. Clear decisions.*
