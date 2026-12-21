# Marketing performance & experiment — findings

![SQL-based analysis preview, not Power BI](analysis_preview.png)

**Scope:** 1,092 synthetic day/channel/country rows; separate 3,000 fictional experiment sessions. 6,832 campaign conversions, NOK 447,540.26 ad spend; attributed revenue includes paid and non-paid channels.

## Decision brief
- Paid Search: 5.56x ROAS and NOK 198.78 paid-media CAC; Paid Social: 5.40x ROAS and NOK 205.16 CAC. Combined paid-only ROAS is 5.48x, paid-media CAC NOK 201.96.
- Including organic and email attributed revenue in the paid ROAS numerator would materially inflate the metric. Organic and email exposure costs are not recorded, so organic CAC is unknown—not free.
- The A/B sample has 70/1,500 conversions for A (4.67%) vs 85/1,500 for B (5.67%). Observed +1.00 percentage point (+21.43% relative), but the two-sided pooled proportions z-test gives p=0.216. Approximate 95% confidence interval for the rate difference: −0.58 to +2.58 percentage points. No demonstrated winner at the 5% significance level.

**Recommendation:** do not automatically transfer the budget or declare B the winner. Review marginal paid-media efficiency and comparable cohorts; plan a pre-specified follow-up experiment with realistic traffic, a minimum detectable effect and random assignment.

## Calculation and controls
CTR = total clicks / total impressions; CVR = conversions / sessions. Paid ROAS filters both spend and revenue to ChannelGroup=Paid. Paid CAC filters both spend and new-customer counts to paid. Null if cost is unavailable or denominator zero. Experiment is a separate dataset, not joined to campaigns. Statistical test is illustrative and assumes independent randomized sessions; those assumptions are not verified for real users. Evidence: [channel results](channel_results.csv), [experiment results](experiment_results.csv).

## Desktop acceptance
Verify all totals and paid ROAS/CAC with each channel filter; organic and email ROAS should show blank. Separate experiment page must not be affected by unrelated campaign filters. Use clear labels for approximate uncertainty, observed difference and attributed revenue.

**Limitation:** fabricated attribution and outcomes, not actual marketing performance or incremental revenue. No user-level deduplication or experiment instrumentation.
