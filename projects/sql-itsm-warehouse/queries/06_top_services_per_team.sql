-- Business question: For each owning team, what are the 2 noisiest services?
-- Skills: ROW_NUMBER() PARTITION BY, multi-table joins
WITH ranked AS (
  SELECT t.team_name, s.service_name, COUNT(*) AS incidents,
         ROW_NUMBER() OVER (PARTITION BY t.team_key ORDER BY COUNT(*) DESC) AS rn
  FROM fact_incident i
  JOIN dim_service s ON s.service_key = i.service_key
  JOIN dim_team t    ON t.team_key = s.owner_team_key
  GROUP BY t.team_key, s.service_key
)
SELECT team_name, service_name, incidents FROM ranked WHERE rn <= 2 ORDER BY team_name, rn;
