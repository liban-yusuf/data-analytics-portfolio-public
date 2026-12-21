# Retail pricing & sales intelligence — findings

![SQL-based analysis preview, not Power BI](analysis_preview.png)

**Scope:** 3,683 synthetic order lines, 1,500 orders, 6,013 units, September–November 2026. Total revenue NOK 199,605.65, gross profit NOK 67,777.05 and gross margin 33.96%.

## Decision brief
- October → November revenue rose NOK 1,747.03 (+2.63%) while gross profit fell NOK 437.37 (−1.89%) and gross margin fell 1.54 percentage points.
- The exact two-factor bridge attributes NOK +3,626.92 to more units at October's weighted unit price, and NOK −1,879.89 to lower realised unit price/product mix at November's volume. This is an accounting decomposition, not a causal estimate.
- Gross margin was 36.57%, 29.33%, and 20.66% on lines with 0%, 10% and 20% discounts respectively. Basisvarer had the lowest category margin (31.17%). The composition of discounted products varies, so the discount association is not an estimate of promotion impact.

**Recommendation:** review promotion profitability by comparable product, shop and week. Test controlled promotion policies and monitor lost margin, incremental volume and stockouts before changing prices.

## Calculation and controls
Revenue = sum(quantity × recorded net unit price in øre) / 100. Do not subtract discount twice. Gross profit = sum(quantity × (recorded unit price − unit cost)) / 100. Margin uses ratio of total profit and revenue. Distinct order counts use OrderID, not LineID. The October–November bridge reconciles exactly before rounding. Evidence: [monthly results](monthly_results.csv), [category results](category_results.csv), [discount results](discount_results.csv).

## Desktop acceptance
Cards must match verified totals. Date, shop and category filters must produce SQL-matching results. DAX measures use integer money columns and distinct order counts. Test sorting by month and ensure discounts are not deducted twice. Use a fresh report if applying the draft TMDL.

**Limitation:** fictional data, three months only, no actual inventory, competitor prices or costs beyond recorded unit costs.
