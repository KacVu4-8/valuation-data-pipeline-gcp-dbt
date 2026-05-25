{{ config(materialized='table') }}

WITH date_range AS (
  SELECT 
    MIN(created_date) AS min_date,
    MAX(created_date) AS max_date
  FROM {{ ref('stg_valuation') }}
),
date_spine AS (
  SELECT 
    date 
  FROM date_range,
  UNNEST(GENERATE_DATE_ARRAY(
    COALESCE(min_date, '2025-01-01'), 
    COALESCE(max_date, CURRENT_DATE()), 
    INTERVAL 1 DAY
  )) AS date
)
SELECT
    date,
    EXTRACT(YEAR FROM date) AS year,
    EXTRACT(QUARTER FROM date) AS quarter,
    EXTRACT(MONTH FROM date) AS month,
    EXTRACT(DAY FROM date) AS day,
    EXTRACT(DAYOFWEEK FROM date) AS day_of_week,
    'Tháng ' || FORMAT_DATE('%m', date) AS month_name,
    'Q' || EXTRACT(QUARTER FROM date) AS quarter_name
FROM date_spine
