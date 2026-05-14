# File: scripts/bq_executor.py
from google.cloud import bigquery
import os
import logging
from config.settings import PROJECT_ID, GCP_KEY_PATH

if os.path.exists(GCP_KEY_PATH):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GCP_KEY_PATH

def execute_bq_sql(file_path):
    """Đọc file SQL, thay thế PROJECT_ID và thực thi trên BigQuery."""
    client = bigquery.Client()
    
    if not os.path.exists(file_path):
        logging.error(f"Không tìm thấy file SQL: {file_path}")
        return
    
    with open(file_path, 'r', encoding='utf-8') as f:
        sql = f.read()
    
    # Thay thế placeholder
    sql = sql.replace("your_project", PROJECT_ID)
    
    logging.info(f"Đang thực thi SQL trên BigQuery: {file_path}")
    try:
        query_job = client.query(sql)
        query_job.result() # Đợi query hoàn thành
        logging.info(f"Thực thi thành công: {file_path}")
    except Exception as e:
        logging.error(f"Lỗi khi thực thi SQL trên BigQuery: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Test: execute_bq_sql("sql/bigquery/silver/stg_valuation.sql")
    pass
