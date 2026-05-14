-- sql/marts/mart_sales_dashboard.sql
CREATE SCHEMA IF NOT EXISTS marts;
CREATE OR REPLACE VIEW marts.mart_sales_dashboard AS
SELECT 
    f.created_date,
    b.branch_id AS branch_name,
    b.branch_type,
    c.customer_type_name,
    f.revenue_vnd,
    f.valuation_id
FROM gold.fact_valuation f
LEFT JOIN gold.dim_branch b ON f.branch_sk = b.branch_sk
LEFT JOIN gold.dim_customer_type c ON f.customer_type_sk = c.customer_type_sk;