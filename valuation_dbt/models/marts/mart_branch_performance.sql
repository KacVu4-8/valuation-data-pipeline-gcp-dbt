{{ config(
    materialized='table',
    partition_by={
      "field": "report_month",
      "data_type": "int64",
      "range": { "start": 1, "end": 12, "interval": 1 }
    },
    cluster_by=['branch_name']
) }}

WITH int_rev AS (
    SELECT * FROM {{ ref('int_branch_revenue') }}
)
SELECT 
    branch_name,
    report_month,
    report_year,
    total_requests,
    total_revenue,
    RANK() OVER(PARTITION BY report_year, report_month ORDER BY total_revenue DESC) as branch_rank
FROM int_rev
