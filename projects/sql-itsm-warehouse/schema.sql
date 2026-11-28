-- ITSM Operations Data Warehouse (star schema) — SQLite syntax; notes for SQL Server / Oracle inline.
PRAGMA foreign_keys = ON;

CREATE TABLE dim_date (
  date_key      INTEGER PRIMARY KEY,   -- yyyymmdd
  full_date     TEXT NOT NULL,
  year          INTEGER, quarter INTEGER, month INTEGER, month_name TEXT,
  week_of_year  INTEGER, is_weekend INTEGER
);
CREATE TABLE dim_team (
  team_key INTEGER PRIMARY KEY, team_name TEXT NOT NULL, department TEXT
);
CREATE TABLE dim_service (
  service_key INTEGER PRIMARY KEY, service_name TEXT NOT NULL,
  tier TEXT CHECK (tier IN ('Tier 1','Tier 2','Tier 3')),
  owner_team_key INTEGER REFERENCES dim_team(team_key)
);
CREATE TABLE fact_problem (
  problem_id INTEGER PRIMARY KEY, service_key INTEGER REFERENCES dim_service(service_key),
  opened_at TEXT NOT NULL, closed_at TEXT, root_cause_category TEXT, status TEXT
);
CREATE TABLE fact_incident (
  incident_id INTEGER PRIMARY KEY,
  service_key INTEGER NOT NULL REFERENCES dim_service(service_key),
  assigned_team_key INTEGER REFERENCES dim_team(team_key),
  problem_id INTEGER REFERENCES fact_problem(problem_id),
  priority TEXT CHECK (priority IN ('P1','P2','P3','P4')),
  opened_at TEXT NOT NULL, resolved_at TEXT,
  status TEXT, sla_target_minutes INTEGER
);
CREATE TABLE fact_change (
  change_id INTEGER PRIMARY KEY,
  service_key INTEGER NOT NULL REFERENCES dim_service(service_key),
  change_type TEXT CHECK (change_type IN ('Standard','Normal','Emergency')),
  scheduled_at TEXT NOT NULL, completed_at TEXT,
  outcome TEXT CHECK (outcome IN ('Successful','Failed','Rolled Back')),
  caused_incident_id INTEGER REFERENCES fact_incident(incident_id)
);
CREATE INDEX ix_inc_open ON fact_incident(opened_at);
CREATE INDEX ix_inc_svc  ON fact_incident(service_key);
CREATE INDEX ix_chg_svc  ON fact_change(service_key);
