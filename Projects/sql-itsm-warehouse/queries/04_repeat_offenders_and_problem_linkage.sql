-- Business question: Which services generate the most incidents, and how much is covered by a Problem record?
-- Skills: CTEs, ranking, ratio metrics, LEFT JOIN
WITH svc AS (
  SELECT service_key,
         COUNT(*) AS incidents,
         SUM(priority IN ('P1','P2')) AS high_sev,
         SUM(problem_id IS NOT NULL AND problem_id <> '') AS linked_to_problem
  FROM fact_incident GROUP BY service_key
)
SELECT RANK() OVER (ORDER BY incidents DESC) AS rnk,
       s.service_name, s.tier, v.incidents, v.high_sev,
       ROUND(100.0 * v.linked_to_problem / v.incidents, 1) AS pct_with_problem_record,
       ROUND(SUM(v.incidents) OVER (ORDER BY v.incidents DESC) * 100.0 / SUM(v.incidents) OVER (), 1) AS cumulative_pct
FROM svc v JOIN dim_service s USING (service_key)
ORDER BY rnk
LIMIT 10;
