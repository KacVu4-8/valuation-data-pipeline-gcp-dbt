# File: main.py
import os
import logging
import subprocess
from scripts.data_profiling import profile_data
from scripts.data_cleaner import clean_financial_data
from scripts.metrics_engine import analyze_branch_kpi, analyze_customer_segment
from scripts.advanced_analytics import analyze_seasonality_trends
from scripts.exporter import export_business_reports
from scripts.sql_runner import run_sql_pipeline
from scripts.cloud_ingestion import upload_to_gcs, setup_cloud_logging
from scripts.bq_loader import load_gcs_to_bigquery
from config.settings import PROJECT_ID, GCS_BUCKET_NAME, GCP_KEY_PATH, LOCAL_SILVER_PARQUET, GCS_DEST_PATH, BIGQUERY_DATASETS

def setup_directories():
    """Tạo cấu trúc thư mục nếu chưa tồn tại."""
    folders = ['data/raw', 'data/processed', 'data/exports', 
               'reports', 'charts', 'logs', 'dashboard_exports',
               'warehouse/bronze', 'warehouse/silver', 'warehouse/gold', 'warehouse/marts']
    for f in folders:
        os.makedirs(f, exist_ok=True)

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    setup_directories()
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
    
    # Kích hoạt Cloud Logging nếu có Key
    # if os.path.exists(GCP_KEY_PATH):
    #     setup_cloud_logging()
    
    try:
        # Bước 1: Bronze Layer & Profiling
        logging.info("--- BƯỚC 1: BRONZE LAYER & PROFILING ---")
        df_raw, _ = profile_data('data/raw/2025.xlsx')
        
        # Bước 2: Silver Layer (Cleaning & Audit)
        logging.info("--- BƯỚC 2: SILVER LAYER (CLEANING & AUDIT) ---")
        df_silver = clean_financial_data(df_raw)
        
        # Bước 3: Python Analytics (KPIs)
        logging.info("--- BƯỚC 3: PYTHON ANALYTICS (KPIs) ---")
        branch_df = analyze_branch_kpi(df_silver)
        cust_df = analyze_customer_segment(df_silver)
        trend_df = analyze_seasonality_trends(df_silver)
        
        # Bước 4: Export Python Reports
        logging.info("--- BƯỚC 4: EXPORTING PYTHON REPORTS ---")
        export_business_reports(branch_df, cust_df, trend_df)
        
        # Bước 5: Gold/Marts Layer (SQL Pipeline & DQ)
        logging.info("--- BƯỚC 5: GOLD/MARTS LAYER (SQL PIPELINE & DQ) ---")
        run_sql_pipeline()
        
        # Bước 6: Cloud Migration (GCS & BigQuery)
        if os.path.exists(GCP_KEY_PATH):
            logging.info("--- BƯỚC 6: CLOUD MIGRATION (GCS & BIGQUERY) ---")
            
            # 6.1 Upload to GCS
            success_upload = upload_to_gcs(GCS_BUCKET_NAME, LOCAL_SILVER_PARQUET, GCS_DEST_PATH)
            
            if success_upload:
                # 6.2 Load to BigQuery Bronze
                bronze_table = f"{BIGQUERY_DATASETS['bronze']}.raw_data"
                gcs_uri = f"gs://{GCS_BUCKET_NAME}/{GCS_DEST_PATH}"
                load_gcs_to_bigquery(gcs_uri, bronze_table)
                
                # 6.3 Run dbt Transformations (Modern Data Stack)
                logging.info("--- BƯỚC 7: DBT TRANSFORMATIONS (Modern Data Stack) ---")
                try:
                    # Chạy dbt run từ thư mục valuation_dbt
                    process = subprocess.run(
                        ["dbt", "run"], 
                        cwd="valuation_dbt", 
                        capture_output=True, 
                        text=True, 
                        check=True
                    )
                    logging.info("🚀 dbt run thành công!")
                    logging.info(process.stdout[-500:]) # Log đoạn cuối của output
                except subprocess.CalledProcessError as e:
                    logging.error(f"❌ dbt run thất bại: {e.stderr}")
                    raise
                
                logging.info("🚀 Dữ liệu đã được đưa lên Cloud và biến đổi thành công!")
            else:
                logging.warning("⚠️ Upload GCS thất bại, bỏ qua bước BigQuery.")
        else:
            logging.info("--- BỎ QUA BƯỚC CLOUD (Không tìm thấy GCP Key) ---")
        
        logging.info("--- 🚀 EDW PIPELINE HOÀN TẤT THÀNH CÔNG ---")
        
    except Exception as e:
        logging.error(f"PIPELINE THẤT BẠI: {str(e)}")