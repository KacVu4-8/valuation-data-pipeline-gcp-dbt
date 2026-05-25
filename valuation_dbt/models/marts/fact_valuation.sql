{{ config(
    materialized='table',
    partition_by={
      "field": "created_date",
      "data_type": "date"
    },
    cluster_by=['branch_sk', 'employee_sk', 'creator_sk', 'controller_sk']
) }}

SELECT
    valuation_id,
    FARM_FINGERPRINT(branch_name) AS branch_sk,
    FARM_FINGERPRINT(specialist_name) AS employee_sk,
    FARM_FINGERPRINT(customer_type_name) AS customer_type_sk,
    FARM_FINGERPRINT(creator_name) AS creator_sk,
    FARM_FINGERPRINT(controller_name) AS controller_sk,
    FARM_FINGERPRINT(bank_name) AS bank_sk,
    current_stage,
    revenue_vnd,
    total_fee_vnd,
    paid_amount_vnd,
    debt_amount_vnd,
    created_date,
    _inserted_at
FROM {{ ref('stg_valuation') }}
