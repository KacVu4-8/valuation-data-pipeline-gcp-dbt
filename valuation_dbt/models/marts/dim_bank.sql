{{ config(materialized='table') }}

WITH banks AS (
    SELECT DISTINCT bank_name FROM {{ ref('stg_valuation') }}
    WHERE bank_name IS NOT NULL AND bank_name != '' AND bank_name != 'nan'
)
SELECT
    FARM_FINGERPRINT(bank_name) AS bank_sk,
    bank_name
FROM banks
