# Power BI Desktop — three model-validated learning cases

**23 December 2026 · Power BI Desktop 2.161.851.0 · synthetic data only**

[Download native Power BI project files (.zip)](PowerBI_Portfolio_Model_Validated_2026-12-23.zip) · [Original cases, SQL controls and reproducible chart previews](../cases/README.md)

The package contains three editable Power BI Project (.pbip) files, report definitions for four pages, 47 visual objects, embedded Power Query data and DAX measures. The learning cases were prepared with assistance; the evidence documents what the models actually calculate, not independent personal authorship or employer results.

## Model verification

All three projects opened in Power BI Desktop, their local semantic models were fully refreshed, and DAX calculations were reconciled to independent SQL controls.

| Case | Actual Desktop engine results | Evidence |
|---|---|---|
| Retail pricing and sales | 1,500 orders · 3,683 lines · NOK 199,605.65 revenue · 33.96% gross margin | [Runtime checks](Retail_runtime_verification.json) |
| Marketing performance and A/B test | 6,832 conversions · paid ROAS 5.48× · paid CAC NOK 201.96 · A/B difference 1 percentage point, inconclusive | [Runtime checks](Marketing_runtime_verification.json) |
| Operations / staffing | 1,092 shift summaries · 36,052 actual hours · 109.74% baseline coverage | [Runtime checks](Operations_runtime_verification.json) |

Retail multi-filter context (November, Butikk A, Basisvarer): 88 distinct orders, 109 order lines and NOK 5,985.57 revenue. The distinct-count measure cannot be summed across product categories. Marketing's organic and email channels correctly return blank for paid metrics, and the synthetic A/B sample does not establish a winner. Operations baseline has zero unmet hours; the separate adverse-scenario exercise in the original case demonstrates the gap logic.

## Open and reproduce

1. Extract the ZIP to a short path.
2. Open Retail/Retail.pbip, Marketing/Marketing.pbip or Operations/Operations.pbip in Power BI Desktop.
3. Refresh the report and run its VERIFY.dax queries.
4. Check labels, chart rendering, filter interaction and save a .pbix locally if needed.

**Scope:** Desktop model open, refresh, DAX calculations and selected filter contexts passed. Visual definitions were schema-validated, but final visual rendering, interactive clicking and PBIX export have not yet been visually verified. No Power BI service deployment or real business results are claimed.

Archive SHA-256: `02b9caccbf82b7ed4adc767cdd05642eb5fbe646eeb78a97dffd8456c247b5df`.

No private employer records, identifiable customer data or credentials are included.
