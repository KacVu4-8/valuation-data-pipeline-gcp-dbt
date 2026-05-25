{{ config(materialized='table') }}

WITH specialists AS (
    SELECT DISTINCT specialist_name FROM {{ ref('stg_valuation') }}
    WHERE specialist_name IS NOT NULL
)
SELECT
    FARM_FINGERPRINT(specialist_name) AS employee_sk,
    specialist_name AS employee_name
FROM specialists
