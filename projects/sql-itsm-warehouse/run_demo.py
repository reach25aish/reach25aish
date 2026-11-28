"""Build SQLite DB from schema + CSVs, run every query, save results/*.csv. Usage: python run_demo.py"""
import sqlite3, csv, glob, os
here = os.path.dirname(os.path.abspath(__file__))
db = os.path.join(here, "itsm.db")
if os.path.exists(db): os.remove(db)
con = sqlite3.connect(db)
con.executescript(open(f"{here}/schema.sql").read())
order = ["dim_date","dim_team","dim_service","fact_problem","fact_incident","fact_change"]
for t in order:
    with open(f"{here}/data/{t}.csv") as f:
        r = csv.reader(f); cols = next(r)
        rows = [[(v if v != "" else None) for v in row] for row in r]
        con.executemany(f"INSERT INTO {t} ({','.join(cols)}) VALUES ({','.join('?'*len(cols))})", rows)
con.commit()
os.makedirs(f"{here}/results", exist_ok=True)
for q in sorted(glob.glob(f"{here}/queries/*.sql")):
    name = os.path.basename(q)[:-4]
    stmts = [s.strip() for s in open(q).read().split(";") if s.strip() and not all(l.startswith("--") for l in s.strip().splitlines())]
    for n, s in enumerate(stmts, 1):
        cur = con.execute(s)
        rows = cur.fetchall(); hdr = [d[0] for d in cur.description]
        out = f"{here}/results/{name}{'' if len(stmts)==1 else f'_part{n}'}.csv"
        with open(out, "w", newline="") as f:
            c = csv.writer(f); c.writerow(hdr); c.writerows(rows)
        print(f"\n== {os.path.basename(out)} ==")
        print(" | ".join(hdr))
        for r in rows[:12]: print(" | ".join(str(x) for x in r))
os.remove(db)  # keep the repo lean; it is rebuilt on every run
