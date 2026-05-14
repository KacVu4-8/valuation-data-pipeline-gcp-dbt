CREATE SCHEMA IF NOT EXISTS gold;

-- Tạo bảng nếu chưa tồn tại (chỉ chạy lần đầu)
CREATE TABLE IF NOT EXISTS gold.fact_valuation (
    valuation_id INTEGER PRIMARY KEY,
    branch_sk VARCHAR,
    customer_type_sk VARCHAR,
    revenue_vnd DECIMAL(18,2),
    valuation_count INTEGER,
    created_date DATE,
    _inserted_at TIMESTAMP,
    _updated_at TIMESTAMP
);

-- Thực hiện Incremental Load (UPSERT)
MERGE INTO gold.fact_valuation AS target
USING silver.stg_valuation AS source
ON target.valuation_id = source.valuation_id

-- Cập nhật nếu đã có và có thay đổi (chỉ mang tính minh họa nếu stg cập nhật lại)
WHEN MATCHED THEN
    UPDATE SET 
        branch_sk = md5(source.branch_name),
        customer_type_sk = md5(source.customer_type),
        revenue_vnd = source.revenue_vnd,
        created_date = source.created_date,
        _updated_at = CURRENT_TIMESTAMP

-- Thêm mới nếu chưa có
WHEN NOT MATCHED THEN
    INSERT (valuation_id, branch_sk, customer_type_sk, revenue_vnd, valuation_count, created_date, _inserted_at, _updated_at)
    VALUES (
        source.valuation_id, 
        md5(source.branch_name), 
        md5(source.customer_type), 
        source.revenue_vnd, 
        1, 
        source.created_date, 
        source._inserted_at, 
        CURRENT_TIMESTAMP
    );