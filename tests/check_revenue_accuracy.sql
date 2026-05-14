-- tests/check_revenue_accuracy.sql
SELECT valuation_id, revenue_vnd
FROM silver.stg_valuation
WHERE revenue_vnd < 0;
