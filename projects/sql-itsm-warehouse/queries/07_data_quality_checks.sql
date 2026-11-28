-- Data-quality / validation suite: every check returns the count of offending rows (expect 0 in production).
-- Mirrors the reconciliation and validation work done before publishing high-stakes reports.
SELECT 'resolved_before_opened' AS check_name, COUNT(*) AS failing_rows
  FROM fact_incident WHERE resolved_at IS NOT NULL AND resolved_at <> '' AND resolved_at < opened_at
UNION ALL
SELECT 'status_resolved_but_no_timestamp', COUNT(*)
  FROM fact_incident WHERE status = 'Resolved' AND (resolved_at IS NULL OR resolved_at = '')
UNION ALL
SELECT 'orphan_service_keys', COUNT(*)
  FROM fact_incident i LEFT JOIN dim_service s USING (service_key) WHERE s.service_key IS NULL
UNION ALL
SELECT 'duplicate_incident_ids', COUNT(*) FROM (SELECT incident_id FROM fact_incident GROUP BY 1 HAVING COUNT(*) > 1)
UNION ALL
SELECT 'sla_target_mismatch', COUNT(*) FROM fact_incident
  WHERE sla_target_minutes <> CASE priority WHEN 'P1' THEN 60 WHEN 'P2' THEN 240 WHEN 'P3' THEN 1440 ELSE 4320 END
UNION ALL
SELECT 'change_links_to_missing_incident', COUNT(*)
  FROM fact_change c LEFT JOIN fact_incident i ON i.incident_id = c.caused_incident_id
  WHERE c.caused_incident_id IS NOT NULL AND c.caused_incident_id <> '' AND i.incident_id IS NULL;
