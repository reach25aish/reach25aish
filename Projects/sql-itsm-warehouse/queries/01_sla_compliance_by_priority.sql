-- Business question: Are we meeting resolution SLAs, and where are we weakest?
-- Skills: CTE, conditional aggregation, date math
WITH resolved AS (
  SELECT i.*, (julianday(resolved_at) - julianday(opened_at)) * 1440.0 AS resolution_min
  FROM fact_incident i
  WHERE status = 'Resolved' AND resolved_at IS NOT NULL AND resolved_at >= opened_at
)
SELECT priority,
       COUNT(*)                                            AS resolved_incidents,
       ROUND(AVG(resolution_min), 0)                       AS avg_resolution_min,
       ROUND(100.0 * SUM(resolution_min <= sla_target_minutes) / COUNT(*), 1) AS sla_met_pct
FROM resolved
GROUP BY priority
ORDER BY priority;
