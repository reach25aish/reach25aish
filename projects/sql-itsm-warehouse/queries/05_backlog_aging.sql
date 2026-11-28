-- Business question: How old is the open backlog? (as-of 2025-12-31)
-- Skills: CASE bucketing, as-of reporting
SELECT CASE
         WHEN age_days <= 7  THEN '0-7 days'
         WHEN age_days <= 30 THEN '8-30 days'
         WHEN age_days <= 90 THEN '31-90 days'
         ELSE '90+ days' END AS age_bucket,
       COUNT(*) AS open_incidents
FROM (SELECT julianday('2025-12-31') - julianday(opened_at) AS age_days
      FROM fact_incident WHERE status = 'Open')
GROUP BY 1
ORDER BY MIN(age_days);
