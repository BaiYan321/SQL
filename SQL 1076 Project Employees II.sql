SELECT project_id
FROM (
    SELECT project_id, COUNT(project_id) AS num
    FROM Project
    GROUP BY project_id
    ORDER BY num DESC) AS a
LIMIT 1