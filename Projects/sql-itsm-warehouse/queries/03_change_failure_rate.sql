-- Business question: Which change types / services fail most, and how many failures caused incidents?
-- Skills: joins, conditional aggregation, HAVING
SELECT c.change_type,
       COUNT(*)                                                           AS changes,
       SUM(c.outcome <> 'Successful')                                     AS failed_or_rolled_back,
       ROUND(100.0 * SUM(c.outcome <> 'Successful') / COUNT(*), 1)        AS failure_rate_pct,
       SUM(c.caused_incident_id IS NOT NULL AND c.caused_incident_id <> '') AS caused_incidents
FROM fact_change c
GROUP BY c.change_type
ORDER BY failure_rate_pct DESC;

-- Top services by failure rate (min. 40 changes to avoid small-sample noise)
SELECT s.service_name, s.tier, COUNT(*) AS changes,
       ROUND(100.0 * SUM(c.outcome <> 'Successful') / COUNT(*), 1) AS failure_rate_pct
FROM fact_change c JOIN dim_service s USING (service_key)
GROUP BY s.service_key
HAVING COUNT(*) >= 40
ORDER BY failure_rate_pct DESC
LIMIT 5;
