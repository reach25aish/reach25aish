# Power BI build guide (≈ 45 minutes)

1. **Load** the four CSVs (Get data → Text/CSV). For `fact_response`, use the M in `power_query.m`.
2. **Model view** — relationships (all single-direction, many-to-one into the dimensions):
   - `fact_response[employee_id]` → `dim_employee[employee_id]`
   - `fact_response[question_id]` → `dim_question[question_id]`
   - `fact_response[wave_id]`     → `dim_wave[wave_id]`
   Hide key columns on the fact table. Mark `dim_wave[wave_end_date]` as the date column; sort by it.
3. **Measures** — create a `_Measures` table (Enter data, blank) and paste everything in `dax_measures.dax`.
4. **Page 1 – Executive Overview**
   - 3 card visuals: `Favorable %`, `eNPS`, `Response Rate %` (add `Favorable % Δ vs Prior` as the reference label).
   - Line chart: axis `dim_wave[wave_end_date]`, values `Favorable %`; add `eNPS` on a secondary axis.
   - Bar chart: axis `dim_question[theme]`, values `Favorable %`, sorted descending.
   - Slicers: department, location, tenure band (sync across pages).
5. **Page 2 – Where to Act**
   - Matrix: rows `department`, columns `theme`, values `Favorable % (Protected)`; Cell elements → Background color → *Rules* on `Favorable Status` (or <65% red, 65-75% amber, >75% green).
   - Decomposition tree: analyze `Favorable %` explained by department, tenure band, location.
6. **Page 3 – Department drill-through**: add `department` to Drill-through well; reuse trend + tenure bar; add a text box with 3 auto-updating insights using Smart Narrative.
7. **Security** — Modeling → Manage roles → *Department Lead* with the RLS filter in `dax_measures.dax`; test with *View as*.
8. **Polish** — consistent theme (View → Themes), titles that state the insight ("Nursing workload is the lowest-scoring theme"), tooltips page, bookmarks for Reset filters.
9. **Publish** to Power BI Service; save a PDF and screenshots to `/screenshots` for this repo.
