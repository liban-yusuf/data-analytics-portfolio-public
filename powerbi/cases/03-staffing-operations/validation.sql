-- Samlet
SELECT COUNT(*) AS rows,SUM(RequiredHours) required,SUM(PlannedHours) planned,SUM(ActualHours) actual,SUM(AbsenceHours) absence,SUM(OvertimeHours) overtime,ROUND(1.0*SUM(ActualHours)/SUM(RequiredHours),6) coverage,ROUND(1.0*SUM(AbsenceHours)/SUM(PlannedHours),6) absence_rate,SUM(DemandUnits) demand,SUM(CompletedUnits) completed FROM FactStaffing;

-- Avdeling og vakt
SELECT u.UnitName,f.Shift,SUM(f.RequiredHours) required,SUM(f.ActualHours) actual,SUM(f.ActualHours)-SUM(f.RequiredHours) gap,ROUND(1.0*SUM(f.ActualHours)/SUM(f.RequiredHours),6) coverage FROM FactStaffing f JOIN DimUnit u USING(UnitID) GROUP BY u.UnitName,f.Shift ORDER BY u.UnitName,f.Shift;

-- Feilrader
SELECT COUNT(*) FROM FactStaffing WHERE ActualHours != PlannedHours-AbsenceHours+OvertimeHours OR AbsenceHours>PlannedHours OR RequiredHours<=0 OR CompletedUnits>DemandUnits OR ActualHours<0 OR RowID IN (SELECT RowID FROM FactStaffing GROUP BY RowID HAVING COUNT(*)>1);

-- Feilrader dimensjon
SELECT COUNT(*) FROM FactStaffing f LEFT JOIN DimUnit u USING(UnitID) LEFT JOIN DimDate d USING(Date) WHERE u.UnitID IS NULL OR d.Date IS NULL;