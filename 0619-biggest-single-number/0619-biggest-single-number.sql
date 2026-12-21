# Write your MySQL query statement below
SELECT MAX(CASE WHEN cnt = 1 THEN num END) AS num
FROM (
    SELECT num, COUNT(num) AS cnt
    FROM MyNumbers
    GROUP BY num
) AS Counts;

