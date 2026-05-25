WITH source AS (
    SELECT * FROM {{ source('valuation_bronze', 'raw_data') }}
)
SELECT
    CAST(id AS INT64) AS valuation_id,
    TRIM(chi_nhanh_tru_so) AS branch_name,
    TRIM(chuyen_vien_thuc_hien) AS specialist_name,
    TRIM(loai_khach_hang) AS customer_type_name,
    TRIM(nguoi_tao) AS creator_name,
    TRIM(kiem_soat_vien) AS controller_name,
    TRIM(on_vi_yeu_cau) AS bank_name,
    TRIM(giai_oan_hien_tai) AS current_stage,
    CAST(REPLACE(CAST(doanh_thu AS STRING), '.', '') AS FLOAT64) AS revenue_vnd,
    CAST(REPLACE(CAST(tong_phi_dich_vu AS STRING), '.', '') AS FLOAT64) AS total_fee_vnd,
    CAST(REPLACE(CAST(tong_thanh_toan AS STRING), '.', '') AS FLOAT64) AS paid_amount_vnd,
    CAST(REPLACE(CAST(con_no AS STRING), '.', '') AS FLOAT64) AS debt_amount_vnd,
    COALESCE(
        CAST(TIMESTAMP_MICROS(CAST(ngay_tao / 1000 AS INT64)) AS DATE),
        CAST(TIMESTAMP_MICROS(CAST(thang_nam / 1000 AS INT64)) AS DATE)
    ) AS created_date,
    CAST(_inserted_at AS TIMESTAMP) AS _inserted_at
FROM source
WHERE id IS NOT NULL
