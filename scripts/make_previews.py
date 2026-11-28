"""Render preview charts from each project's data (used on the website). Run: python scripts/make_previews.py"""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, TEAL, AMBER, MUTE = "#1d2433", "#0f766e", "#d97706", "#8b93a1"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":MUTE,
                     "axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,"axes.titleweight":"bold","axes.titlesize":12,"axes.titlelocation":"left"})
def save(fig,name): fig.savefig(f"{R}/assets/img/{name}.png",dpi=160,bbox_inches="tight",facecolor="white"); plt.close(fig)

m = pd.read_csv(f"{R}/projects/sql-itsm-warehouse/results/02_mttr_trend_rolling.csv")
fig,ax = plt.subplots(figsize=(6.4,3.4))
ax.plot(m.month,m.mttr_hours,color=MUTE,lw=1.2,marker="o",ms=3,label="Monthly MTTR")
ax.plot(m.month,m.mttr_3mo_rolling,color=TEAL,lw=2.6,label="3-month rolling")
ax.set_xticks(range(0,len(m),6)); ax.set_xticklabels(m.month[::6]); ax.set_ylabel("Hours"); ax.legend(frameon=False)
ax.set_title("Mean time to resolve is falling (SQL window functions)"); save(fig,"sql-mttr")

f = pd.read_csv(f"{R}/projects/tableau-healthcare-kpi/data/fact_provider_monthly.csv").merge(pd.read_csv(f"{R}/projects/tableau-healthcare-kpi/data/dim_provider.csv"),on="provider_id")
w = f.groupby("specialty").apply(lambda g:(g.new_patient_wait_days*g.visits).sum()/g.visits.sum()).sort_values()
fig,ax = plt.subplots(figsize=(6.4,3.4))
ax.barh(w.index,w.values,color=[AMBER if v>21 else TEAL for v in w.values]); ax.axvline(21,color=INK,ls="--",lw=1)
ax.text(21.3,0.1,"21-day target",fontsize=8,color=INK); ax.set_xlabel("Avg new-patient wait (days, visit-weighted)")
ax.set_title("Access gaps by specialty (Tableau view)"); save(fig,"tableau-access")

r = pd.read_csv(f"{R}/projects/powerbi-pulse-survey/data/fact_response.csv").merge(pd.read_csv(f"{R}/projects/powerbi-pulse-survey/data/dim_question.csv"),on="question_id")
fav = r[r.theme!="eNPS"].groupby("wave_id").score.apply(lambda s:(s>=4).mean()*100)
fig,ax = plt.subplots(figsize=(6.4,3.4))
ax.plot(fav.index,fav.values,color=TEAL,lw=2.6,marker="o"); ax.axhline(75,color=AMBER,ls="--",lw=1); ax.text(0,75.6,"75% target",fontsize=8,color=AMBER)
ax.set_ylim(50,80); ax.set_ylabel("% favorable"); ax.set_title("Engagement trend by survey wave (Power BI view)"); save(fig,"powerbi-trend")
print("previews saved")
