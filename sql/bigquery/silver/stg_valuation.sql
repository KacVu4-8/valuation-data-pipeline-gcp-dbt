-- sql/bigquery/silver/stg_valuation.sql
-- Giai đoạn Silver: Transform dữ liệu từ Bronze (Raw Native Table)

CREATE OR REPLACE TABLE `your_project.valuation_silver.stg_valuation` AS
SELECT
    CAST(id AS INT64) AS valuation_id,
    GENERATE_UUID() AS row_id,
    CAST(chi_nhanh_tru_so AS STRING) AS branch_name,
    FARM_FINGERPRINT(CAST(chi_nhanh_tru_so AS STRING)) AS branch_sk,
    CAST(loai_khach_hang AS STRING) AS customer_type,
    FARM_FINGERPRINT(CAST(loai_khach_hang AS STRING)) AS customer_type_sk,
    CAST(doanh_thu AS FLOAT64) AS revenue_vnd,
    -- Chuyển đổi từ Nanoseconds sang Date
    CAST(TIMESTAMP_MICROS(CAST(ngay_tao / 1000 AS INT64)) AS DATE) AS created_date,
    CAST(_inserted_at AS TIMESTAMP) AS _inserted_at
FROM `your_project.valuation_bronze.raw_data`;
