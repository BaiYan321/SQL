SELECT b.business_id
FROM (
    SELECT e.business_id, 
        SUM(CASE WHEN e.occurrences > t.avg_perf THEN 1 ELSE 0 END) AS above_avg
    FROM Events AS e
    LEFT JOIN (
        SELECT event_type, AVG(occurrences) AS avg_perf
        FROM Events
        GROUP BY 1) AS t
    ON e.event_type = t.event_type
    GROUP BY 1) AS b
WHERE b.above_avg>1