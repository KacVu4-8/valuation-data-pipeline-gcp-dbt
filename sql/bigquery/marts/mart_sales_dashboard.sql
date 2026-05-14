-- sql/bigquery/marts/mart_sales_dashboard.sql
-- Lớp Marts: View phục vụ trực tiếp cho Power BI

CREATE OR REPLACE VIEW `your_project.valuation_marts.mart_sales_dashboard` AS
SELECT 
    f.valuation_id,
    f.created_date,
    b.branch_id,
    b.branch_type,
    c.customer_type_name,
    f.revenue_vnd,
    -- Tính toán thêm các chỉ số trực tiếp trên BQ để Power BI chạy nhanh hơn
    EXTRACT(MONTH FROM f.created_date) AS month,
    EXTRACT(QUARTER FROM f.created_date) AS quarter
FROM `your_project.valuation_gold.fact_valuation` f
LEFT JOIN `your_project.valuation_gold.dim_branch` b ON f.branch_sk = b.branch_sk
LEFT JOIN `your_project.valuation_gold.dim_customer_type` c ON f.customer_type_sk = c.customer_type_sk;
