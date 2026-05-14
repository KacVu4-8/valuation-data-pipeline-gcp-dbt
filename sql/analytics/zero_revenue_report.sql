-- sql/analytics/zero_revenue_report.sql
-- Thống kê số lượng hồ sơ có doanh thu bằng 0 hoặc null theo chi nhánh
SELECT branch_name, COUNT(valuation_id) AS zero_revenue_count
FROM silver.stg_valuation
WHERE revenue_vnd <= 0 OR revenue_vnd IS NULL
GROUP BY branch_name
ORDER BY zero_revenue_count DESC;
