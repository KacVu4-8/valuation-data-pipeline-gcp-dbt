{{ config(materialized='table') }}

WITH types AS (
    SELECT DISTINCT customer_type_name FROM {{ ref('stg_valuation') }}
    WHERE customer_type_name IS NOT NULL
)
SELECT
    FARM_FINGERPRINT(customer_type_name) AS customer_type_sk,
    customer_type_name
FROM types
