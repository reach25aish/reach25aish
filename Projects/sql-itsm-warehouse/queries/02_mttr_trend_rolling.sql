-- Business question: Is mean time to resolve improving month over month?
-- Skills: window functions (LAG, rolling AVG), date bucketing
WITH monthly AS (
  SELECT strftime('%Y-%m', opened_at) AS month,
         COUNT(*) AS incidents,
         AVG((julianday(resolved_at) - julianday(opened_at)) * 24.0) AS mttr_hours
  FROM fact_incident
  WHERE status = 'Resolved' AND resolved_at >= opened_at
  GROUP BY 1
)
SELECT month, incidents, ROUND(mttr_hours, 1) AS mttr_hours,
       ROUND(AVG(mttr_hours) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 1) AS mttr_3mo_rolling,
       ROUND(100.0 * (mttr_hours - LAG(mttr_hours) OVER (ORDER BY month)) / LAG(mttr_hours) OVER (ORDER BY month), 1) AS mom_change_pct
FROM monthly
ORDER BY month;
