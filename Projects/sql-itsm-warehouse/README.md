# SQL — IT Operations (ITSM) Data Warehouse & Analytics

**Business problem:** Operations leadership needs trustworthy answers about incident resolution, change risk and problem management across a service portfolio — from a clean, validated warehouse.

> Modelled on infrastructure-analytics work (Incident / Change / Problem Management reporting). **All data is synthetic** (`generate_data.py`, seed 42).

## Star schema
`dim_date` · `dim_team` · `dim_service` · `fact_incident` (6,500) · `fact_change` (2,800) · `fact_problem` (260) — see `schema.sql`.

## Queries (all tested; outputs in `results/`)
| # | File | Question | SQL techniques |
|---|---|---|---|
| 01 | `01_sla_compliance_by_priority.sql` | Are we meeting resolution SLAs? | CTE, conditional aggregation |
| 02 | `02_mttr_trend_rolling.sql` | Is MTTR improving? | `LAG`, rolling `AVG() OVER` |
| 03 | `03_change_failure_rate.sql` | Which changes/services fail most? | joins, `HAVING` |
| 04 | `04_repeat_offenders_and_problem_linkage.sql` | Noisiest services & problem coverage | `RANK`, cumulative % (Pareto) |
| 05 | `05_backlog_aging.sql` | How old is the open backlog? | `CASE` bucketing |
| 06 | `06_top_services_per_team.sql` | Top-2 noisy services per team | `ROW_NUMBER() PARTITION BY` |
| 07 | `07_data_quality_checks.sql` | Is the data fit for reporting? | validation / reconciliation suite |

The data deliberately contains 2 injected defects so query 07 demonstrates real QA catches (a resolve-before-open timestamp and a "Resolved" row with no timestamp).

## Run it
```bash
python generate_data.py   # optional: regenerates data/*.csv
python run_demo.py        # builds a temporary SQLite DB, runs all queries, writes results/*.csv
```
Syntax is SQLite; for SQL Server swap `julianday()` → `DATEDIFF(minute, …)` and `strftime` → `FORMAT`/`EOMONTH`.

## Sample insight
3-month rolling MTTR fell from ~24 hrs (Jan-2024) to ~17.6 hrs (Dec-2025), a ~28% improvement, while Emergency changes fail ~8× as often as Standard changes (22.5% vs 2.9%).
