# File: cloud_functions/main.py
import functions_framework
from google.cloud import bigquery
import os

# Cấu hình (Có thể dùng biến môi trường khi deploy)
PROJECT_ID = os.environ.get('GCP_PROJECT_ID', 'valuation-project-2025')
DATASET_BRONZE = "valuation_bronze"
DATASET_SILVER = "valuation_silver"
DATASET_GOLD = "valuation_gold"

@functions_framework.cloud_event
def gcs_to_bigquery_trigger(cloud_event):
    """Triggered by a change to a Cloud Storage bucket."""
    data = cloud_event.data
    bucket = data["bucket"]
    name = data["name"]
    
    # Chỉ xử lý nếu file nằm trong folder bronze/ và là file parquet
    if not (name.startswith("bronze/") and name.endswith(".parquet")):
        print(f"Bỏ qua file không hợp lệ: {name}")
        return

    print(f"Phát hiện file mới: gs://{bucket}/{name}")
    client = bigquery.Client()

    # 1. Load dữ liệu từ GCS vào BigQuery Bronze
    table_id = f"{PROJECT_ID}.{DATASET_BRONZE}.raw_data"
    uri = f"gs://{bucket}/{name}"
    
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    load_job = client.load_table_from_uri(uri, table_id, job_config=job_config)
    load_job.result()
    print(f"Đã load xong Bronze: {load_job.output_rows} dòng.")

    # 2. Chạy SQL Transformation (Silver & Gold)
    # Lưu ý: Trong Cloud Function, ta có thể viết trực tiếp SQL hoặc đọc từ file
    sql_silver = f"""
    CREATE OR REPLACE TABLE `{PROJECT_ID}.{DATASET_SILVER}.stg_valuation` AS
    SELECT *, FARM_FINGERPRINT(id) as row_hash FROM `{table_id}`;
    """
    
    sql_gold = f"""
    MERGE `{PROJECT_ID}.{DATASET_GOLD}.fact_valuation` T
    USING `{PROJECT_ID}.{DATASET_SILVER}.stg_valuation` S
    ON T.valuation_id = CAST(S.id AS INT64)
    WHEN MATCHED THEN
      UPDATE SET revenue_vnd = S.doanh_thu, _updated_at = CURRENT_TIMESTAMP()
    WHEN NOT MATCHED THEN
      INSERT (valuation_id, revenue_vnd, _updated_at)
      VALUES (CAST(S.id AS INT64), S.doanh_thu, CURRENT_TIMESTAMP());
    """
    
    for sql in [sql_silver, sql_gold]:
        query_job = client.query(sql)
        query_job.result()
        print(f"Thực thi thành công SQL Transformation.")

    print("--- HOÀN TẤT PIPELINE TỰ ĐỘNG ---")
