# Retail pricing & sales intelligence
**Status:** synthetic dataset and SQL checks verified; Power BI report not yet built or tested.

## Question
Explain monthly revenue, average unit price, order value and gross margin using 1,500 fictional orders (3,683 order lines) across three fictional shops, 12 products and September–November 2026.

## Model and grain
FactSales: one row per order line. Join DimProduct[ProductID], DimStore[StoreID] and DimDate[SaleDate] to the matching key in FactSales, each 1:* with single-direction filtering. Date columns must be dates; unit price/cost are integer øre. Do not sum prices or confuse order lines with orders. The TMDL file includes nine proposed measures and data; apply only to a new blank model and check results in Desktop.

## Report tasks
- KPI cards: sales, gross profit, gross margin, distinct orders, average order value.
- Monthly revenue and units; category contribution and store filter. Compare price, quantity and discount mix.
- Drill down into a category where price or margin changes. Explain observed association, not causal promotion impact.

## Reference totals from SQLite
| Measure | Value |
|---|---:|
| Distinct orders | 1,500 |
| Order lines | 3,683 |
| Units | 6,013 |
| Revenue | 199,605.65 NOK |
| Gross profit | 67,777.05 NOK |

Run the shared validator and read `validation_queries.sql`. Reconcile every KPI before publishing real screenshots. No actual retailer, shop or transaction data is used.
