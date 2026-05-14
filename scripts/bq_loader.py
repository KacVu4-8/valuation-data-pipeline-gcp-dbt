# File: scripts/bq_loader.py
from google.cloud import bigquery
import os
import logging

KEY_PATH = "config/gcp-key.json"
if os.path.exists(KEY_PATH):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = KEY_PATH

def load_gcs_to_bigquery(uri, table_id):
    """Load file Parquet từ GCS vào bảng BigQuery Native."""
    client = bigquery.Client()
    
    # Cấu hình job load
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE, # Ghi đè lớp Bronze
    )

    logging.info(f"Đang load dữ liệu từ {uri} vào BigQuery {table_id}...")
    try:
        load_job = client.load_table_from_uri(uri, table_id, job_config=job_config)
        load_job.result() # Đợi job hoàn thành
        logging.info(f"Đã load thành công {load_job.output_rows} dòng vào {table_id}.")
        return True
    except Exception as e:
        logging.error(f"Lỗi khi load vào BigQuery: {e}")
        return False

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Ví dụ: load_gcs_to_bigquery("gs://bucket/path.parquet", "project.dataset.table")
    pass
