# File: scripts/data_profiling.py
import pandas as pd
import logging
import os

# Cấu hình logging chuẩn
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("logs/data_profiling.log", encoding='utf-8'),
        logging.StreamHandler()
    ]
)

def profile_data(file_path: str) -> tuple[pd.DataFrame, pd.Series]:
    """Đọc và thống kê tổng quan dữ liệu gốc."""
    logging.info(f"Loading data from {file_path}")
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    elif file_path.endswith('.xlsx') or file_path.endswith('.xls'):
        df = pd.read_excel(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path}")

    # Chuyển đổi toàn bộ cột object thành string để tương thích Parquet
    df.columns = df.columns.astype(str)
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].astype(str)
        
    # Lưu dưới dạng Bronze Layer
    bronze_path = 'warehouse/bronze/bronze_valuation.parquet'
    os.makedirs(os.path.dirname(bronze_path), exist_ok=True)
    df.to_parquet(bronze_path, index=False)
    logging.info(f"Đã lưu Bronze Layer tại: {bronze_path}")
    
    # 1. Schema & Datatypes
    logging.info(f"Dataset shape: {df.shape}")
    
    # 2. Missing Values Report
    missing_report = df.isnull().sum()
    missing_report = missing_report[missing_report > 0].sort_values(ascending=False)
    
    # 3. Check duplicate IDs
    duplicates = df['ID'].duplicated().sum()
    logging.info(f"Found {duplicates} duplicate IDs.")
    
    # Xuất báo cáo text
    with open('reports/missing_value_report.txt', 'w', encoding='utf-8') as f:
        f.write("BÁO CÁO DỮ LIỆU THIẾU (MISSING VALUES)\n")
        f.write(missing_report.to_string())
        
    return df, missing_report

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    df_raw, missing_info = profile_data('data/raw/2025.xlsx')