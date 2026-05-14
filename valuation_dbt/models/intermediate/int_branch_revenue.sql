WITH stg_val AS (
    SELECT * FROM {{ ref('stg_valuation') }}
)
SELECT 
    branch_name,
    EXTRACT(MONTH FROM created_date) AS report_month,
    EXTRACT(YEAR FROM created_date) AS report_year,
    COUNT(valuation_id) AS total_requests,
    SUM(revenue_vnd) AS total_revenue
FROM stg_val
GROUP BY 1, 2, 3
