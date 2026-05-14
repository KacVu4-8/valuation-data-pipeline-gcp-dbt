-- tests/check_duplicates.sql
SELECT valuation_id, COUNT(*)
FROM silver.stg_valuation
GROUP BY valuation_id
HAVING COUNT(*) > 1;
