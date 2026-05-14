# File: scripts/cloud_ingestion.py
from google.cloud import storage, bigquery, logging as cloud_logging
import os
import logging

def setup_cloud_logging():
    """Thiết lập bắn Log từ Python trực tiếp lên GCP Cloud Logging."""
    try:
        client = cloud_logging.Client()
        client.setup_logging()
        logging.info("--- Đã kết nối hệ thống Cloud Logging ---")
    except Exception as e:
        # Không raise lỗi để tránh dừng pipeline nếu chỉ lỗi logging
        print(f"Cảnh báo: Không thể thiết lập Cloud Logging ({e}). Pipeline sẽ tiếp tục với log local.")

# Cấu hình đường dẫn Key (Bạn cần để file JSON vào đây)
KEY_PATH = "config/gcp-key.json"
if os.path.exists(KEY_PATH):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = KEY_PATH

def upload_to_gcs(bucket_name, source_file_name, destination_blob_name):
    """Đẩy file từ local lên GCS bucket."""
    try:
        storage_client = storage.Client()
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(destination_blob_name)
        
        logging.info(f"Đang tải {source_file_name} lên gs://{bucket_name}/{destination_blob_name}...")
        blob.upload_from_filename(source_file_name)
        logging.info("Tải lên Cloud Storage hoàn tất.")
        return True
    except Exception as e:
        logging.error(f"Lỗi khi upload lên GCS: {e}")
        return False

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    # Test upload
    BUCKET = "valuation-data-lake-prod" # Thay bằng tên bucket của bạn
    SOURCE = "warehouse/silver/silver_valuation.parquet"
    DEST = "bronze/2025/silver_valuation.parquet"
    
    if os.path.exists(SOURCE):
        upload_to_gcs(BUCKET, SOURCE, DEST)
    else:
        logging.error(f"Không tìm thấy file nguồn: {SOURCE}")
