{{ config(
    materialized='table',
    partition_by={
      "field": "created_date",
      "data_type": "date"
    },
    cluster_by=['branch_sk']
) }}

SELECT
    valuation_id,
    FARM_FINGERPRINT(branch_name) AS branch_sk,
    revenue_vnd,
    created_date,
    _inserted_at
FROM {{ ref('stg_valuation') }}
