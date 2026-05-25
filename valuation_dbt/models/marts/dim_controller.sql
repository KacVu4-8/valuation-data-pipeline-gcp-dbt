{{ config(materialized='table') }}

WITH controllers AS (
    SELECT DISTINCT controller_name FROM {{ ref('stg_valuation') }}
    WHERE controller_name IS NOT NULL AND controller_name != ''
)
SELECT
    FARM_FINGERPRINT(controller_name) AS controller_sk,
    controller_name
FROM controllers
