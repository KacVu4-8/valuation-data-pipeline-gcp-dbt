# File: config/settings.py
import os

# GCP Configuration
PROJECT_ID = "valuation-project-2025" # THAY THẾ BẰNG PROJECT ID CỦA BẠN
GCS_BUCKET_NAME = "valuation-data-lake-prod"
GCP_KEY_PATH = "config/gcp-key.json"

# Database Configuration
BIGQUERY_DATASETS = {
    "bronze": f"{PROJECT_ID}.valuation_bronze",
    "silver": f"{PROJECT_ID}.valuation_silver",
    "gold": f"{PROJECT_ID}.valuation_gold",
    "marts": f"{PROJECT_ID}.valuation_marts"
}

# Local Paths
LOCAL_SILVER_PARQUET = "warehouse/silver/silver_valuation.parquet"
GCS_DEST_PATH = "bronze/2025/silver_valuation.parquet"
