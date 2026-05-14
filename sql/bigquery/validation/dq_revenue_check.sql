-- sql/bigquery/validation/dq_revenue_check.sql
-- View này dùng để Monitoring. Nếu có dữ liệu xuất hiện ở đây = Cảnh báo lỗi.

CREATE OR REPLACE VIEW `your_project.valuation_validation.dq_revenue_check` AS
SELECT 
    valuation_id, 
    revenue_vnd,
    created_date,
    'Revenue is NULL or Negative' AS issue_description,
    CURRENT_TIMESTAMP() AS check_timestamp
FROM `your_project.valuation_silver.stg_valuation`
WHERE revenue_vnd IS NULL OR revenue_vnd < 0;
