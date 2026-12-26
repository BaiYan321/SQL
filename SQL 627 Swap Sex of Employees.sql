WITH cte AS (
    SELECT name,
    continent
FROM Student
ORDER BY name ASC
)

SELECT CASE WHEN continent="America" THEN name END AS America,
       CASE WHEN continent="Asia" THEN name END AS Asia,
       CASE WHEN continent="Europe" THEN name END AS Europe
FROM cte


--改正版，不然有问题
WITH cte AS (
    SELECT name,
           continent,
           ROW_NUMBER() OVER (PARTITION BY continent ORDER BY name) AS rn
    FROM Student
)
SELECT MAX(CASE WHEN continent = 'America' THEN name END) AS "America",
       MAX(CASE WHEN continent = 'Asia'    THEN name END) AS "Asia",
       MAX(CASE WHEN continent = 'Europe'  THEN name END) AS "Europe"
FROM cte
GROUP BY rn
ORDER BY rn;

