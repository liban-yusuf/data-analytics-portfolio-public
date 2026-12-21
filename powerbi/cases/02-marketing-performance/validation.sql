-- Samlet
SELECT COUNT(*) AS rows, SUM(Impressions) impressions, SUM(Clicks) clicks, SUM(Sessions) sessions, SUM(Conversions) conversions, SUM(NewCustomers) new_customers, SUM(SpendCents)/100.0 spend, SUM(AttributedRevenueCents)/100.0 revenue, ROUND(1.0*SUM(Clicks)/SUM(Impressions),6) ctr, ROUND(1.0*SUM(Conversions)/SUM(Sessions),6) cvr FROM FactCampaign;

-- Kanal
SELECT c.Channel, SUM(f.SpendCents)/100.0 spend, SUM(f.Conversions) conversions, SUM(f.AttributedRevenueCents)/100.0 revenue, ROUND(1.0*SUM(f.AttributedRevenueCents)/NULLIF(SUM(f.SpendCents),0),4) roas FROM FactCampaign f JOIN DimChannel c USING (ChannelID) GROUP BY c.Channel ORDER BY c.Channel;

-- A/B syntetisk
SELECT Variant,COUNT(*) sessions,SUM(Converted) conversions,ROUND(1.0*SUM(Converted)/COUNT(*),6) conversion_rate FROM FactExperiment GROUP BY Variant;

-- Feilrader
SELECT COUNT(*) FROM FactCampaign WHERE Clicks>Impressions OR Sessions>Clicks OR Conversions>Sessions OR NewCustomers>Conversions OR SpendCents<0 OR AttributedRevenueCents<0 OR RowID IN (SELECT RowID FROM FactCampaign GROUP BY RowID HAVING COUNT(*)>1);

-- Feilrader dimensjon
SELECT COUNT(*) FROM FactCampaign f LEFT JOIN DimDate d USING(Date) LEFT JOIN DimChannel c USING(ChannelID) WHERE d.Date IS NULL OR c.ChannelID IS NULL;