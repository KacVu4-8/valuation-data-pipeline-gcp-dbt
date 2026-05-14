-- Tạo Schema
CREATE SCHEMA IF NOT EXISTS silver;

-- Load trực tiếp từ Parquet và tạo bảng Staging (DuckDB syntax)
CREATE OR REPLACE TABLE silver.stg_valuation AS 
SELECT 
    -- Cast datatype chuẩn mực
    CAST(id AS INTEGER) AS valuation_id,
    CAST(ngay_tao AS DATE) AS created_date,
    thang AS created_month,
    quy AS created_quarter,
    
    -- Xử lý text
    TRIM(chi_nhanh_tru_so) AS branch_name,
    TRIM(loai_khach_hang) AS customer_type,
    TRIM(don_vi_yeu_cau) AS request_unit,
    TRIM(chuyen_vien_thuc_hien) AS exec_specialist,
    
    -- Xử lý measures
    CAST(doanh_thu AS DECIMAL(18,2)) AS revenue_vnd,
    
    -- Metadata
    _inserted_at,
    CURRENT_TIMESTAMP AS dwh_inserted_at
FROM read_parquet('warehouse/silver/silver_valuation.parquet');