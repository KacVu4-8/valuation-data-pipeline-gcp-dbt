{{ config(materialized='table') }}

WITH stg_val AS (
    SELECT DISTINCT branch_name FROM {{ ref('stg_valuation') }}
)
SELECT
    FARM_FINGERPRINT(branch_name) AS branch_sk,
    branch_name,
    CASE 
        WHEN branch_name LIKE '%Hồ Chí Minh%' THEN 'South'
        WHEN branch_name LIKE '%Hà Nội%' THEN 'North'
        ELSE 'Other'
    END AS region
FROM stg_val
