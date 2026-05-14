{{ config(materialized='table') }}

WITH date_spine AS (
  -- Mở rộng từ 2020 đến 2026 để bao phủ mọi dữ liệu lịch sử và tương lai
  SELECT 
    date 
  FROM UNNEST(GENERATE_DATE_ARRAY('2020-01-01', '2026-12-31', INTERVAL 1 DAY)) AS date
)
SELECT
    date,
    EXTRACT(YEAR FROM date) AS year,
    EXTRACT(QUARTER FROM date) AS quarter,
    EXTRACT(MONTH FROM date) AS month,
    EXTRACT(DAY FROM date) AS day,
    EXTRACT(DAYOFWEEK FROM date) AS day_of_week,
    FORMAT_DATE('%B', date) AS month_name,
    FORMAT_DATE('%Q', date) AS quarter_name
FROM date_spine
