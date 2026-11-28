"""SYNTHETIC healthcare-operations KPI data for a Tableau dashboard. No real patient/provider data."""
import csv, random, datetime as dt, os
random.seed(7)
OUT = os.path.join(os.path.dirname(__file__), "data"); os.makedirs(OUT, exist_ok=True)
clinics = [("C01","Bayview Clinic","San Francisco","Bay Area",37.77,-122.42),("C02","Oakwood Clinic","Oakland","Bay Area",37.80,-122.27),
 ("C03","Santa Clara Medical","Santa Clara","South Bay",37.35,-121.95),("C04","Los Altos Family","Los Altos","South Bay",37.38,-122.11),
 ("C05","Capitol Health","Sacramento","Central Valley",38.58,-121.49),("C06","Delta Care","Stockton","Central Valley",37.96,-121.29),
 ("C07","Coastline Medical","Santa Cruz","Central Coast",36.97,-122.03),("C08","Napa Valley Clinic","Napa","North Bay",38.30,-122.29)]
with open(f"{OUT}/dim_clinic.csv","w",newline="") as f:
    c=csv.writer(f); c.writerow(["clinic_id","clinic_name","city","region","latitude","longitude"]); c.writerows(clinics)
specs = ["Primary Care","Cardiology","Orthopedics","Dermatology","Pediatrics","OB/GYN","Endocrinology","Behavioral Health"]
base_wait = {"Primary Care":12,"Cardiology":21,"Orthopedics":24,"Dermatology":30,"Pediatrics":8,"OB/GYN":14,"Endocrinology":28,"Behavioral Health":26}
providers=[]
for i in range(1,97):
    sp=specs[(i-1)%8]; providers.append((f"P{i:03d}",f"Provider {i:03d}",sp,random.choice(clinics)[0],random.choice([.6,.8,1.0,1.0,1.0]),random.randint(2,30)))
with open(f"{OUT}/dim_provider.csv","w",newline="") as f:
    c=csv.writer(f); c.writerow(["provider_id","provider_name","specialty","clinic_id","fte","years_experience"]); c.writerows(providers)
rows=[]
months=[dt.date(2024+(m//12),m%12+1,1) for m in range(24)]
for pid,_,sp,cl,fte,yrs in providers:
    quality = random.gauss(0,1)               # persistent provider effect
    for k,m in enumerate(months):
        season = 1.1 if m.month in (1,2,12) else (0.92 if m.month in (7,8) else 1.0)
        visits = max(40,int(random.gauss(380,35)*fte*season))
        wait = max(1,random.gauss(base_wait[sp]*(1.12-0.012*k),3.5))
        noshow = min(.3,max(.02,random.gauss(.085-.002*k,.015)))
        sat = min(5,max(3,random.gauss(4.35+.1*quality,.12)))
        a1c = min(1,max(.4,random.gauss(.68+.015*k/12+.03*quality,.04))) if sp in ("Primary Care","Endocrinology") else ""
        referral = min(1,max(.5,random.gauss(.84+.02*quality,.05)))
        rows.append([pid,m.isoformat(),visits,round(wait,1),round(noshow,4),round(sat,2),round(a1c,3) if a1c!="" else "",round(referral,3)])
with open(f"{OUT}/fact_provider_monthly.csv","w",newline="") as f:
    c=csv.writer(f); c.writerow(["provider_id","month","visits","new_patient_wait_days","no_show_rate","patient_satisfaction_1to5","diabetes_a1c_control_rate","referral_completion_rate"]); c.writerows(rows)
print(len(rows),"provider-month rows")
