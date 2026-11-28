# Tableau build guide (≈ 40 minutes) — use free **Tableau Public**

1. **Connect** → Text file → `dim_provider.csv`. Drag `fact_provider_monthly.csv` in (join on `provider_id`), then `dim_clinic.csv` (join on `clinic_id`). Set `month` to Date; `latitude`/`longitude` to geographic roles.
2. **Create** the fields in `calculated_fields.md`; add a *Wait Target Days* parameter (default 21).
3. **Sheets**
   - *KPI tiles*: Total Visits, Avg New-Patient Wait, No-Show Rate, Satisfaction (BANs with delta vs prior month).
   - *Access by specialty*: bar of `Avg New-Patient Wait` by specialty with a reference line at the target; color by `Meets Access Target`.
   - *No-show trend*: line over `month` with 3-month moving average.
   - *Clinic map*: symbol map on lat/long, size = visits, color = wait days.
   - *Provider scatter*: x = visits, y = satisfaction, color = `Sat Quartile`, detail = provider.
4. **Dashboard** (1200×800 fixed or Automatic): KPI row on top, map + specialty bars in the middle, trend + scatter below. Add filters (region, specialty, date range) as *Apply to worksheets → Selected*; use a sheet as a filter on the map; add a dashboard action for provider drill-down.
5. **Design**: one accent colour, grey for context, titles that state the insight; tooltips with provider and clinic context.
6. **Publish** to Tableau Public (*Server → Tableau Public → Save to Tableau Public*), then paste the URL into `README.md` and the website's project card.
