"""Generate reproducible analysis and charts from the synthetic case datasets."""
from pathlib import Path
import csv, math, json
from validate_cases import load_case, validate
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.titleweight":"bold","axes.labelcolor":"#304255","text.color":"#142B42","figure.facecolor":"#F7FAFC","axes.facecolor":"#F7FAFC"})
TEAL="#087E8B"; NAVY="#142B42"; AMBER="#D98B32"
def query(db, folder, name, sql):
    result=db.execute(sql)
    rows=result.fetchall()
    with (folder/(name+".csv")).open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow([d[0] for d in result.description]);w.writerows(rows)
    return rows
def fig(folder,title,subtitle,draw):
    f,ax=plt.subplots(1,2,figsize=(12,5.5),layout="constrained")
    f.get_layout_engine().set(rect=(0,.075,1,.925))
    f.suptitle(title,fontsize=20,weight="bold",color=NAVY)
    draw(ax)
    f.text(.51,.022,subtitle+" • Synthetic learning data • Python/SQLite visual, not Power BI",ha="center",fontsize=9,color="#455A64")
    f.savefig(folder/"analysis_preview.png",dpi=170,bbox_inches="tight",pad_inches=.25);plt.close(f)
def retail():
    folder=BASE/"01-retail-pricing";db=load_case(folder)
    a=query(db,folder,"monthly_results","""SELECT substr(SaleDate,1,7) Month,COUNT(DISTINCT OrderID) Orders,SUM(Quantity) Units,SUM(Quantity*UnitPriceCents)/100.0 RevenueNOK,SUM(Quantity*(UnitPriceCents-UnitCostCents))/100.0 GrossProfitNOK,100.0*SUM(Quantity*(UnitPriceCents-UnitCostCents))/SUM(Quantity*UnitPriceCents) MarginPct FROM FactSales GROUP BY 1 ORDER BY 1""")
    b=query(db,folder,"discount_results","""SELECT DiscountPct,COUNT(*) Lines,SUM(Quantity) Units,SUM(Quantity*UnitPriceCents)/100.0 RevenueNOK,100.0*SUM(Quantity*(UnitPriceCents-UnitCostCents))/SUM(Quantity*UnitPriceCents) MarginPct FROM FactSales GROUP BY 1 ORDER BY 1""")
    c=query(db,folder,"category_results","""SELECT Category,SUM(Quantity*UnitPriceCents)/100.0 RevenueNOK,SUM(Quantity*(UnitPriceCents-UnitCostCents))/100.0 GrossProfitNOK,100.0*SUM(Quantity*(UnitPriceCents-UnitCostCents))/SUM(Quantity*UnitPriceCents) MarginPct FROM FactSales JOIN DimProduct USING(ProductID) GROUP BY 1 ORDER BY 4""")
    assert abs(sum(x[3] for x in a)-199605.65)<1e-6
    old,new=a[-2:]
    volume=(new[2]-old[2])*old[3]/old[2]
    price_mix=new[2]*(new[3]/new[2]-old[3]/old[2])
    assert abs(volume+price_mix-(new[3]-old[3]))<1e-6
    def draw(ax):
        ax[0].plot([x[0][5:] for x in a],[x[3]/1000 for x in a],marker="o",linewidth=3,color=TEAL,label="Revenue");ax[0].plot([x[0][5:] for x in a],[x[4]/1000 for x in a],marker="o",linewidth=2,color=NAVY,label="Gross profit");ax[0].set_title("Oct–Nov: revenue up, profit down");ax[0].set_ylabel("NOK thousands");ax[0].set_ylim(0,80);ax[0].legend(frameon=False)
        bars=ax[1].bar([f"{x[0]}%" for x in b],[x[4] for x in b],color=[TEAL,NAVY,AMBER]);ax[1].bar_label(bars,fmt="%.1f%%",padding=3);ax[1].set_ylim(0,43);ax[1].set_title("Margin falls with discount exposure");ax[1].set_ylabel("Gross margin (%)");ax[1].set_xlabel("Discount level")
    fig(folder,"Retail | Pricing & sales","Sep–Nov 2026",draw)
    return {"oct_nov_revenue_change":new[3]-old[3],"volume_effect_nok":volume,"price_mix_effect_nok":price_mix,"oct_nov_profit_change":new[4]-old[4],"oct_nov_margin_pp":new[5]-old[5],"category_lowest_margin":c[0]}
def marketing():
    folder=BASE/"02-marketing-performance";db=load_case(folder)
    a=query(db,folder,"channel_results","""SELECT Channel,ChannelGroup,SUM(SpendCents)/100.0 SpendNOK,SUM(AttributedRevenueCents)/100.0 AttributedRevenueNOK,SUM(Conversions) Conversions,SUM(NewCustomers) NewCustomers,100.0*SUM(Conversions)/SUM(Sessions) CVRPct,CASE WHEN ChannelGroup='Paid' THEN 1.0*SUM(AttributedRevenueCents)/NULLIF(SUM(SpendCents),0) END PaidROAS,CASE WHEN ChannelGroup='Paid' THEN 1.0*SUM(SpendCents)/100/NULLIF(SUM(NewCustomers),0) END PaidCACNOK FROM FactCampaign JOIN DimChannel USING(ChannelID) GROUP BY 1,2 ORDER BY 1""")
    b=query(db,folder,"experiment_results","""SELECT Variant,COUNT(*) Sessions,SUM(Converted) Conversions,1.0*SUM(Converted)/COUNT(*) CVR FROM FactExperiment GROUP BY 1 ORDER BY 1""")
    x,y=b; p1,p2=x[3],y[3]; pooled=(x[2]+y[2])/(x[1]+y[1]); se=math.sqrt(pooled*(1-pooled)*(1/x[1]+1/y[1]));z=(p2-p1)/se;p=math.erfc(abs(z)/math.sqrt(2))
    se_ci=math.sqrt(p1*(1-p1)/x[1]+p2*(1-p2)/y[1]);ci=(p2-p1-1.96*se_ci,p2-p1+1.96*se_ci)
    assert x[1]==y[1]==1500 and x[2]==70 and y[2]==85
    paid=[r for r in a if r[1]=="Paid"]
    assert sum(r[2] for r in paid)==447540.26
    def draw(ax):
        bars=ax[0].bar([r[0] for r in paid],[r[7] for r in paid],color=[TEAL,NAVY]);ax[0].bar_label(bars,fmt="%.2fx",padding=3);ax[0].set_ylim(0,7);ax[0].set_title("Paid channel efficiency");ax[0].set_ylabel("Attributed revenue / ad spend")
        vals=[100*p1,100*p2]; err=[1.96*100*math.sqrt(t*(1-t)/r[1]) for t,r in zip([p1,p2],b)]; bars=ax[1].bar(["A","B"],vals,yerr=err,capsize=5,color=[NAVY,TEAL]);ax[1].set_title("Experiment: inconclusive difference");ax[1].set_ylabel("Conversion rate (%)");ax[1].set_ylim(0,8);ax[1].text(.5,.9,f"Two-sided p = {p:.3f}",transform=ax[1].transAxes,ha="center")
    fig(folder,"Marketing | Channel & experiment","Paid channels only for ROAS; 95% approximate intervals on A/B rates",draw)
    return {"paid_roas":sum(r[3] for r in paid)/sum(r[2] for r in paid),"paid_cac_nok":sum(r[2] for r in paid)/sum(r[5] for r in paid),"A_rate":p1,"B_rate":p2,"delta_pp":100*(p2-p1),"relative_lift_pct":100*(p2-p1)/p1,"p_value":p,"ci_difference_pp":[100*v for v in ci]}
def operations():
    folder=BASE/"03-staffing-operations";db=load_case(folder)
    a=query(db,folder,"shift_results","""SELECT Shift,SUM(RequiredHours) Required,SUM(ActualHours) Actual,SUM(OvertimeHours) Overtime,100.0*SUM(ActualHours)/SUM(RequiredHours) CoveragePct,SUM(CASE WHEN ActualHours<RequiredHours THEN 1 ELSE 0 END) UndercoveredShifts,SUM(MAX(RequiredHours-ActualHours,0)) UnmetHours FROM FactStaffing GROUP BY 1""")
    b=query(db,folder,"unit_shift_results","""SELECT UnitName,Shift,SUM(RequiredHours) Required,SUM(ActualHours) Actual,SUM(OvertimeHours) Overtime,100.0*SUM(ActualHours)/SUM(RequiredHours) CoveragePct FROM FactStaffing JOIN DimUnit USING(UnitID) GROUP BY 1,2""")
    assert sum(r[5] for r in a)==0
    # An isolated scenario, never changes the original CSV or production summary.
    db.execute("CREATE TABLE Scenario AS SELECT * FROM FactStaffing")
    db.execute("UPDATE Scenario SET PlannedHours=RequiredHours-5,AbsenceHours=2,OvertimeHours=0,ActualHours=RequiredHours-7 WHERE RowID='S0001'")
    db.execute("UPDATE Scenario SET PlannedHours=RequiredHours,AbsenceHours=3,OvertimeHours=0,ActualHours=RequiredHours-3 WHERE RowID='S0002'")
    assert db.execute("SELECT COUNT(*) FROM Scenario WHERE ActualHours != PlannedHours-AbsenceHours+OvertimeHours").fetchone()[0]==0
    scenario=query(db,folder,"scenario_test","""SELECT RowID,RequiredHours,PlannedHours,AbsenceHours,OvertimeHours,ActualHours,MAX(RequiredHours-ActualHours,0) UnmetHours FROM Scenario WHERE ActualHours<RequiredHours ORDER BY RowID""")
    assert len(scenario)==2 and sum(r[-1] for r in scenario)==10
    def draw(ax):
        labels=[r[0] for r in a];bars=ax[0].bar(labels,[r[4] for r in a],color=TEAL);ax[0].axhline(100,color=AMBER,linestyle="--",label="100% coverage");ax[0].bar_label(bars,fmt="%.1f%%",padding=3);ax[0].set_ylim(0,135);ax[0].legend(frameon=False);ax[0].set_title("All shift groups exceed 100%");ax[0].set_ylabel("Actual / required (%)")
        bars=ax[1].bar(labels,[r[3] for r in a],color=NAVY);ax[1].bar_label(bars,fmt="%d",padding=3);ax[1].set_ylim(0,950);ax[1].set_title("Overtime remains material");ax[1].set_ylabel("Overtime hours")
    fig(folder,"Operations | Coverage & overtime","Original baseline only; stress test separately",draw)
    return {"baseline_undercovered_rows":0,"scenario_undercovered_rows":2,"scenario_unmet_hours":10,"baseline_excess_hours":sum(r[2]-r[1] for r in a),"overtime_hours":sum(r[3] for r in a)}
if __name__=="__main__":
    validate()
    results={"retail":retail(),"marketing":marketing(),"operations":operations()}
    (BASE/"analysis_results.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    print(json.dumps(results,indent=2))
