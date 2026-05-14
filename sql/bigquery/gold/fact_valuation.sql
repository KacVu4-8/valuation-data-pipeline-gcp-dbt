-- sql/bigquery/gold/fact_valuation.sql
-- Giai đoạn Gold: MERGE dữ liệu từ Silver vào Gold (Incremental Load)

-- 1. Tạo bảng Fact nếu chưa có (Partition by Day, Cluster by Branch)
CREATE TABLE IF NOT EXISTS `your_project.valuation_gold.fact_valuation`
(
    valuation_id INT64,
    branch_sk INT64,
    customer_type_sk INT64,
    revenue_vnd FLOAT64,
    valuation_count INT64,
    created_date DATE,
    _inserted_at TIMESTAMP,
    _updated_at TIMESTAMP
)
PARTITION BY created_date
CLUSTER BY branch_sk;

-- 2. Thực hiện UPSERT (MERGE)
MERGE `your_project.valuation_gold.fact_valuation` T
USING `your_project.valuation_silver.stg_valuation` S
ON T.valuation_id = S.valuation_id
WHEN MATCHED THEN
  UPDATE SET 
    branch_sk = S.branch_sk,
    customer_type_sk = S.customer_type_sk,
    revenue_vnd = S.revenue_vnd,
    _updated_at = CURRENT_TIMESTAMP()
WHEN NOT MATCHED THEN
  INSERT (valuation_id, branch_sk, customer_type_sk, revenue_vnd, valuation_count, created_date, _inserted_at, _updated_at)
  VALUES (S.valuation_id, S.branch_sk, S.customer_type_sk, S.revenue_vnd, 1, S.created_date, S._inserted_at, CURRENT_TIMESTAMP());
