WITH source AS (
    SELECT * FROM {{ source('valuation_bronze', 'raw_data') }}
)
SELECT
    CAST(id AS INT64) AS valuation_id,
    TRIM(chi_nhanh_tru_so) AS branch_name,
    CAST(doanh_thu AS FLOAT64) AS revenue_vnd,
    -- Chuyển đổi từ Nanoseconds sang Date (giống logic đã fix ở bước trước)
    CAST(TIMESTAMP_MICROS(CAST(ngay_tao / 1000 AS INT64)) AS DATE) AS created_date,
    CAST(_inserted_at AS TIMESTAMP) AS _inserted_at
FROM source
WHERE id IS NOT NULL
