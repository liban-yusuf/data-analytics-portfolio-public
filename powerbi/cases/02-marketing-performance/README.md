# Marketing performance & experiment analysis
**Status:** verified synthetic CSV and SQL controls; model script and report design ready for Desktop testing; no finished PBIX.

## Business question
Compare campaign performance by month, channel and country using 1,092 synthetic daily channel/country rows. A separate table contains 3,000 fabricated experiment sessions in two variants; it is not joined to campaign data.

## Relationships and measures
DimChannel[ChannelID] and DimDate[Date] relate 1:* to FactCampaign. FactExperiment is separate. Use integer counts and spend/revenue in øre; dates are date typed. Measure CTR as total clicks / impressions, CVR as conversions / sessions, paid ROAS as paid attributed revenue / paid spend, paid CAC as paid spend / paid new customers. Paid metrics filter both numerator and denominator to paid channels. A zero-ad-spend channel is not necessarily costless. See the standalone model script; only use on a new blank model.

## Report tasks
- Overview: channel and country filters, spend, revenue, CTR, CVR, paid ROAS.
- Channel comparison: paid ROAS and CAC, conversions, attributed revenue. Avoid simple averages of daily percentages.
- Separate experiment page: calculate conversion rates by variant, absolute difference and relative lift. Do not claim significance without an appropriate statistical test.
- Write two action recommendations and one limitation. Attribution is not proof of incremental sales or profit.

Run the shared SQLite checks; source CSVs have no real marketing activity, visitors or client data.
