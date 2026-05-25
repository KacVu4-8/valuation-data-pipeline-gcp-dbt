{{ config(materialized='table') }}

WITH creators AS (
    SELECT DISTINCT creator_name FROM {{ ref('stg_valuation') }}
    WHERE creator_name IS NOT NULL
)
SELECT
    FARM_FINGERPRINT(creator_name) AS creator_sk,
    creator_name
FROM creators
