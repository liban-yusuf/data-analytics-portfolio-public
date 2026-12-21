"""Reproducible verification of synthetic Power BI practice files; Python standard library only."""
from pathlib import Path
import csv, sqlite3, json
from decimal import Decimal
BASE=Path(__file__).resolve().parent
TEXT_COLS={'RowID','LineID','OrderID','SaleDate','Date','StoreID','ProductID','ChannelID','Region','UnitID','ProductName','Category','StoreName','YearMonth','Weekday','Channel','ChannelGroup','Variant','SessionID','UnitName','Shift'}
BASE_MONEY={'BasePriceNOK','BaseCostNOK'}
def load_case(folder):
    db=sqlite3.connect(':memory:')
    for path in sorted(p for p in folder.glob('*.csv') if p.name.startswith(('Fact', 'Dim'))):
        with path.open(encoding='utf-8-sig',newline='') as f:
            r=csv.reader(f); header=next(r)
            kinds=['TEXT' if c in TEXT_COLS else 'REAL' if c in BASE_MONEY else 'INTEGER' for c in header]
            rows=[]
            for row in r:
                assert len(row)==len(header), f'{path.name}: malformed row'
                rows.append(tuple(v if k=='TEXT' else float(v) if k=='REAL' else int(v) for v,k in zip(row,kinds)))
            db.execute(f'CREATE TABLE "{path.stem}" ('+', '.join(f'"{c}" {k}' for c,k in zip(header,kinds))+')')
            db.executemany(f'INSERT INTO "{path.stem}" VALUES('+','.join('?' for _ in header)+')',rows)
    return db
def scalar(db,sql):return db.execute(sql).fetchone()[0]
def check_count(db,table,key,count):
    assert db.execute(f'SELECT COUNT(*),COUNT(DISTINCT {key}) FROM {table}').fetchone()==(count,count)
def validate():
    results={}
    db=load_case(BASE/'01-retail-pricing')
    check_count(db,'FactSales','LineID',3683)
    assert db.execute('SELECT COUNT(DISTINCT OrderID),SUM(Quantity),SUM(Quantity*UnitPriceCents),SUM(Quantity*(UnitPriceCents-UnitCostCents)) FROM FactSales').fetchone()==(1500,6013,19960565,6777705)
    assert scalar(db,'SELECT COUNT(*) FROM FactSales WHERE Quantity<=0 OR UnitPriceCents<0 OR UnitCostCents<0')==0
    assert scalar(db,'SELECT COUNT(*) FROM FactSales f LEFT JOIN DimProduct p USING(ProductID) LEFT JOIN DimStore s USING(StoreID) LEFT JOIN DimDate d USING(SaleDate) WHERE p.ProductID IS NULL OR s.StoreID IS NULL OR d.SaleDate IS NULL')==0
    results['retail']={'rows':3683,'orders':1500,'units':6013,'revenue_nok':199605.65,'gross_profit_nok':67777.05}
    db=load_case(BASE/'02-marketing-performance')
    check_count(db,'FactCampaign','RowID',1092);check_count(db,'FactExperiment','SessionID',3000)
    assert scalar(db,'SELECT COUNT(*) FROM FactCampaign WHERE Clicks>Impressions OR Sessions>Clicks OR Conversions>Sessions OR NewCustomers>Conversions OR SpendCents<0 OR AttributedRevenueCents<0')==0
    assert scalar(db,'SELECT COUNT(*) FROM FactCampaign f LEFT JOIN DimDate d USING(Date) LEFT JOIN DimChannel c USING(ChannelID) WHERE d.Date IS NULL OR c.ChannelID IS NULL')==0
    assert db.execute('SELECT Variant,COUNT(*) FROM FactExperiment GROUP BY Variant ORDER BY Variant').fetchall()==[('A',1500),('B',1500)]
    assert scalar(db,'SELECT COUNT(*) FROM FactExperiment WHERE Converted NOT IN (0,1)')==0
    assert scalar(db,"SELECT COUNT(*) FROM FactCampaign f JOIN DimChannel c USING(ChannelID) WHERE c.ChannelGroup!='Paid' AND f.SpendCents!=0")==0
    m=db.execute('SELECT SUM(Impressions),SUM(Clicks),SUM(Sessions),SUM(Conversions),SUM(SpendCents),SUM(AttributedRevenueCents) FROM FactCampaign').fetchone()
    experiment=db.execute('SELECT Variant,SUM(Converted) FROM FactExperiment GROUP BY Variant ORDER BY Variant').fetchall()
    results['marketing']={'rows':1092,'impressions':m[0],'clicks':m[1],'sessions':m[2],'conversions':m[3],'spend_nok':m[4]/100,'attributed_revenue_nok':m[5]/100,'experiment_conversions':dict(experiment)}
    db=load_case(BASE/'03-staffing-operations')
    check_count(db,'FactStaffing','RowID',1092)
    assert scalar(db,'SELECT COUNT(*) FROM FactStaffing WHERE ActualHours!=PlannedHours-AbsenceHours+OvertimeHours OR AbsenceHours>PlannedHours OR RequiredHours<=0 OR CompletedUnits>DemandUnits OR ActualHours<0')==0
    assert scalar(db,'SELECT COUNT(*) FROM FactStaffing f LEFT JOIN DimDate d USING(Date) LEFT JOIN DimUnit u USING(UnitID) WHERE d.Date IS NULL OR u.UnitID IS NULL')==0
    o=db.execute('SELECT SUM(RequiredHours),SUM(PlannedHours),SUM(ActualHours),SUM(AbsenceHours),SUM(OvertimeHours),SUM(DemandUnits),SUM(CompletedUnits) FROM FactStaffing').fetchone()
    results['operations']=dict(zip(['required_hours','planned_hours','actual_hours','absence_hours','overtime_hours','demand_units','completed_units'],o))
    reference=BASE/'expected_results.json'
    if reference.exists():
        assert results==json.loads(reference.read_text()),'Reference totals differ from checked-in file'
    print(json.dumps(results,indent=2,ensure_ascii=False));print('All synthetic data checks passed.')
    return results
if __name__=='__main__':validate()
