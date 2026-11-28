-- SQLite; bind :start and :end as ISO dates.
WITH counts AS (
 SELECT department,
 SUM(CASE WHEN hire_date<=:start AND (separation_date IS NULL OR separation_date='' OR separation_date>:start) THEN 1 ELSE 0 END) AS opening,
 SUM(CASE WHEN hire_date<=:end AND (separation_date IS NULL OR separation_date='' OR separation_date>:end) THEN 1 ELSE 0 END) AS closing,
 SUM(CASE WHEN separation_date>:start AND separation_date<=:end THEN 1 ELSE 0 END) AS exits
 FROM employees GROUP BY department
)
SELECT *, 200.0*exits/NULLIF(opening+closing,0) AS attrition_pct FROM counts;
