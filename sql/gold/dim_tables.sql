CREATE SCHEMA IF NOT EXISTS gold;

-- 1. Dimension: Branch
CREATE OR REPLACE TABLE gold.dim_branch AS
SELECT 
    md5(branch_name) AS branch_sk, -- Surrogate Key
    branch_name AS branch_id,      -- Natural Key
    CASE 
        WHEN branch_name LIKE '%Chi nhánh%' THEN 'Branch'
        WHEN branch_name LIKE '%Trung tâm%' THEN 'Headquarter'
        ELSE 'Office' 
    END AS branch_type
FROM (SELECT DISTINCT branch_name FROM silver.stg_valuation WHERE branch_name IS NOT NULL);

-- 2. Dimension: Customer Type
CREATE OR REPLACE TABLE gold.dim_customer_type AS
SELECT 
    md5(customer_type) AS customer_type_sk,
    customer_type AS customer_type_name
FROM (SELECT DISTINCT customer_type FROM silver.stg_valuation WHERE customer_type IS NOT NULL);