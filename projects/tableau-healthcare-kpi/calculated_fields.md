# Tableau calculated fields

```text
// Visits (weighted measure base)
Total Visits            = SUM([visits])

// Weighted averages — avoids averaging-of-averages errors
Avg New-Patient Wait    = SUM([new_patient_wait_days] * [visits]) / SUM([visits])
No-Show Rate (wtd)      = SUM([no_show_rate] * [visits]) / SUM([visits])
Avg Satisfaction (wtd)  = SUM([patient_satisfaction_1to5] * [visits]) / SUM([visits])

// Access target flag (parameter-driven)
[Wait Target Days]      = Parameter, default 21
Meets Access Target     = [Avg New-Patient Wait] <= [Wait Target Days]

// Provider vs specialty benchmark (LOD)
Specialty Avg Wait      = { FIXED [specialty], [month] : SUM([new_patient_wait_days]*[visits]) / SUM([visits]) }
Wait vs Specialty (days)= [Avg New-Patient Wait] - [Specialty Avg Wait]

// Trend: month-over-month change in no-shows
No-Show MoM Δ           = ZN([No-Show Rate (wtd)]) - LOOKUP(ZN([No-Show Rate (wtd)]), -1)

// Rolling 3-month satisfaction
Sat 3-Mo Avg            = WINDOW_AVG([Avg Satisfaction (wtd)], -2, 0)

// Quartile band for provider ranking
Sat Quartile            = IF RANK_PERCENTILE([Avg Satisfaction (wtd)]) >= .75 THEN "Top quartile"
                          ELSEIF RANK_PERCENTILE([Avg Satisfaction (wtd)]) >= .25 THEN "Middle" ELSE "Bottom quartile" END

// Diabetes control (only Primary Care / Endocrinology have values)
A1c Control Rate        = AVG([diabetes_a1c_control_rate])
```
