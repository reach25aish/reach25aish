"""SYNTHETIC employee pulse-survey data for a Power BI report. No real employee data."""
import csv, random, datetime as dt, os
random.seed(11)
OUT = os.path.join(os.path.dirname(__file__), "data"); os.makedirs(OUT, exist_ok=True)
depts = {"Clinical Operations":260,"Nursing":340,"IT & Analytics":120,"Finance":90,"HR":60,"Patient Access":170,"Facilities":80,"Revenue Cycle":130}
locs = ["Bay Area","South Bay","Central Valley","Central Coast","North Bay"]
tenure = ["<1 yr","1-3 yrs","3-7 yrs","7-15 yrs","15+ yrs"]
emps=[]; n=1
for d,cnt in depts.items():
    for _ in range(cnt):
        emps.append([f"E{n:04d}",d,random.choice(locs),random.choices(tenure,[14,24,28,22,12])[0],random.choice(["Manager","Individual Contributor","Individual Contributor","Individual Contributor"])]); n+=1
def wr(name,h,r):
    with open(f"{OUT}/{name}.csv","w",newline="") as f: c=csv.writer(f); c.writerow(h); c.writerows(r)
wr("dim_employee",["employee_id","department","location","tenure_band","role_level"],emps)
qs=[("Q01","I understand how my work contributes to our mission","Purpose"),("Q02","I have the tools and information to do my job","Resources"),
    ("Q03","My manager supports my development","Management"),("Q04","I feel recognized for my contributions","Recognition"),
    ("Q05","My workload is manageable","Workload"),("Q06","I feel safe speaking up","Culture"),
    ("Q07","Communication from leadership is clear","Leadership"),("Q08","I see a future for myself here","Growth"),
    ("Q09","My team collaborates effectively","Culture"),("Q10","I would recommend this organization as a place to work (0-10)","eNPS")]
wr("dim_question",["question_id","question_text","theme"],qs)
waves=[("W1","2024-03-31"),("W2","2024-06-30"),("W3","2024-09-30"),("W4","2024-12-31"),("W5","2025-03-31"),("W6","2025-06-30"),("W7","2025-09-30"),("W8","2025-12-31")]
wr("dim_wave",["wave_id","wave_end_date"],waves)
dept_eff={d:random.gauss(0,.25) for d in depts}; dept_eff["Nursing"]-=.25; dept_eff["IT & Analytics"]+=.2
resp=[]
for e in emps:
    emp_bias=random.gauss(0,.45)
    for wi,(w,_) in enumerate(waves):
        if random.random()>0.68+0.015*wi: continue       # response rate rises as the program matures
        for qid,_,th in qs:
            mu=3.6+dept_eff[e[1]]+emp_bias+0.04*wi-(0.35 if (qid=="Q05" and e[1] in("Nursing","Clinical Operations")) else 0)
            if e[3]=="<1 yr": mu+=.2
            if qid=="Q10":
                s=max(0,min(10,round(random.gauss((mu-3.6)*2+7,2))))
            else:
                s=max(1,min(5,round(random.gauss(mu,.8))))
            resp.append([e[0],w,qid,s])
wr("fact_response",["employee_id","wave_id","question_id","score"],resp)
print(len(emps),"employees,",len(resp),"responses")
