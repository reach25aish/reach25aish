"""Generate SYNTHETIC ITSM data (no real employer data). Deterministic via seed."""
import csv, random, datetime as dt, os
random.seed(42)
OUT = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(OUT, exist_ok=True)
def w(name, header, rows):
    with open(f"{OUT}/{name}.csv", "w", newline="") as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)

start, end = dt.date(2024,1,1), dt.date(2025,12,31)
days = [start + dt.timedelta(d) for d in range((end-start).days+1)]
w("dim_date", ["date_key","full_date","year","quarter","month","month_name","week_of_year","is_weekend"],
  [[int(d.strftime("%Y%m%d")), d.isoformat(), d.year, (d.month-1)//3+1, d.month, d.strftime("%B"),
    int(d.strftime("%V")), int(d.weekday()>=5)] for d in days])

teams = [(1,"Network Ops","Infrastructure"),(2,"Database Ops","Infrastructure"),(3,"Compute & Storage","Infrastructure"),
         (4,"Application Support","Engineering"),(5,"Security Ops","Security"),(6,"Service Desk","Operations")]
w("dim_team", ["team_key","team_name","department"], teams)
svc_names = ["Order Management","Payments Gateway","Search API","Data Warehouse","Identity & SSO","Email Platform",
             "Inventory Sync","Reporting Portal","Core Network","Storage Array","Monitoring Stack","Batch Scheduler",
             "Customer Portal","Ad Platform","VPN"]
services = [(i+1, n, random.choices(["Tier 1","Tier 2","Tier 3"],[3,4,3])[0], random.randint(1,6)) for i,n in enumerate(svc_names)]
w("dim_service", ["service_key","service_name","tier","owner_team_key"], services)
tier = {s[0]:s[2] for s in services}
weight = {s[0]: {"Tier 1":3,"Tier 2":2,"Tier 3":1}[s[2]]+random.random() for s in services}

causes = ["Code defect","Capacity","Config error","Hardware failure","Vendor issue","Process gap"]
problems=[]
for pid in range(1,261):
    s = random.choices(list(weight), list(weight.values()))[0]
    o = dt.datetime.combine(random.choice(days[:-60]), dt.time(random.randint(8,17),0))
    closed = None if random.random()<.15 else o+dt.timedelta(days=random.randint(5,70))
    problems.append([pid,s,o.isoformat(sep=" "),closed.isoformat(sep=" ") if closed else "",random.choice(causes),"Closed" if closed else "Open"])
w("fact_problem", ["problem_id","service_key","opened_at","closed_at","root_cause_category","status"], problems)

SLA = {"P1":60,"P2":240,"P3":1440,"P4":4320}
inc=[]
base_mttr = {"P1":36,"P2":135,"P3":680,"P4":2000}
for iid in range(1,6501):
    d = random.choice(days)
    # mild improvement trend over time + seasonality spikes
    trend = 1.25 - 0.35*((d-start).days/len(days))
    o = dt.datetime.combine(d, dt.time(random.randint(0,23), random.randint(0,59)))
    p = random.choices(["P1","P2","P3","P4"],[4,18,50,28])[0]
    s = random.choices(list(weight), list(weight.values()))[0]
    mins = max(5, random.lognormvariate(0,.55)*base_mttr[p]*trend*(1.3 if tier[s]=="Tier 3" else 1))
    res = o+dt.timedelta(minutes=mins)
    open_now = res.date() > end or random.random()<.012
    status = "Open" if open_now else "Resolved"
    pid = random.choice(problems)[0] if random.random()<.22 else ""
    if pid:
        pr = next(x for x in problems if x[0]==pid); s = pr[1]
    inc.append([iid,s,random.randint(1,6),pid,p,o.isoformat(sep=" "),"" if open_now else res.isoformat(sep=" "),status,SLA[p]])
# inject deliberate data-quality defects so the QA queries have something to find
inc[100][6] = (dt.datetime.fromisoformat(inc[100][5])-dt.timedelta(hours=3)).isoformat(sep=" ")  # resolved before opened
inc[205][7] = "Resolved"; inc[205][6] = ""                                                         # resolved w/o timestamp
w("fact_incident", ["incident_id","service_key","assigned_team_key","problem_id","priority","opened_at","resolved_at","status","sla_target_minutes"], inc)

chg=[]
for cid in range(1,2801):
    s = random.choices(list(weight), list(weight.values()))[0]
    t = random.choices(["Standard","Normal","Emergency"],[55,35,10])[0]
    sch = dt.datetime.combine(random.choice(days), dt.time(random.choice([1,2,3,22,23,10,14]),0))
    fail_p = {"Standard":.03,"Normal":.09,"Emergency":.22}[t]
    r = random.random()
    outcome = "Successful" if r>fail_p else random.choice(["Failed","Rolled Back"])
    inc_id = ""
    if outcome!="Successful" and random.random()<.6:
        cand = [i for i in inc if i[1]==s and i[7]=="Resolved"]
        if cand: inc_id = random.choice(cand)[0]
    chg.append([cid,s,t,sch.isoformat(sep=" "),(sch+dt.timedelta(minutes=random.randint(15,240))).isoformat(sep=" "),outcome,inc_id])
w("fact_change", ["change_id","service_key","change_type","scheduled_at","completed_at","outcome","caused_incident_id"], chg)
print("generated:", len(inc),"incidents,",len(chg),"changes,",len(problems),"problems")
