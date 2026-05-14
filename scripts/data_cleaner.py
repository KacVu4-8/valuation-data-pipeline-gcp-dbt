import pandas as pd
import numpy as np
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def clean_financial_data(df: pd.DataFrame) -> pd.DataFrame:
    """Pipeline chuẩn hoá dữ liệu nghiệp vụ."""
    logging.info("Bắt đầu quá trình làm sạch dữ liệu...")
    df_clean = df.copy()
    
    # 1. Chuẩn hóa tên cột (Snake Case chuẩn Database, loại bỏ dấu Tiếng Việt)
    import unicodedata
    import re
    
    def sanitize_column(col):
        # Loại bỏ dấu tiếng Việt
        col = unicodedata.normalize('NFKD', col).encode('ascii', 'ignore').decode('ascii')
        # Chuyển về chữ thường, thay khoảng trắng và ký tự đặc biệt bằng _
        col = col.lower().replace(' ', '_')
        col = re.sub(r'[^a-z0-9_]', '_', col)
        col = re.sub(r'__+', '_', col)
        return col.strip('_')

    df_clean.columns = [sanitize_column(col) for col in df_clean.columns]
    logging.info(f"Các cột sau khi chuẩn hóa: {list(df_clean.columns[:10])}...")
    
    # 1.1 Loại bỏ trùng lặp ID (Data Quality Guardrail)
    initial_rows = len(df_clean)
    df_clean = df_clean.drop_duplicates(subset=['id'])
    if len(df_clean) < initial_rows:
        logging.warning(f"Đã loại bỏ {initial_rows - len(df_clean)} dòng trùng lặp ID.")
    
    # 2. Xử lý cột Doanh thu (Tổng phí dịch vụ)
    def parse_currency(val):
        if pd.isna(val): return 0.0
        if isinstance(val, str):
            val = val.replace('.', '').replace(',', '').strip()
            if val in ['-', '']: return 0.0
            try: return float(val)
            except: return 0.0
        return float(val)
        
    df_clean['doanh_thu'] = df_clean['tong_phi_dich_vu'].apply(parse_currency)
    df_clean['doanh_thu'] = pd.to_numeric(df_clean['doanh_thu'], errors='coerce').fillna(0.0)
    
    # 3. Xử lý DateTime
    df_clean['ngay_tao'] = pd.to_datetime(df_clean['ngay_tao'], errors='coerce')
    df_clean['thang'] = df_clean['ngay_tao'].dt.month
    df_clean['quy'] = df_clean['ngay_tao'].dt.quarter
    
    # 4. Fill Null Values cho Categorical Columns
    cols_to_fix = {
        'chi_nhanh_tru_so': 'chi_nhanh_tru_so',
        'loai_khach_hang': 'loai_khach_hang',
        'don_vi_yeu_cau': 'don_vi_yeu_cau'
    }
    
    for target, source in cols_to_fix.items():
        if source in df_clean.columns:
            df_clean[target] = df_clean[source].fillna('Chưa xác định')
        else:
            logging.warning(f"Không tìm thấy cột {source}, tạo cột trống.")
            df_clean[target] = 'Chưa xác định'
    
    # 5. Xử lý mixed types cho Parquet
    for col in df_clean.select_dtypes(include=['object']).columns:
        df_clean[col] = df_clean[col].astype(str)

    # 6. Audit Columns
    df_clean['_inserted_at'] = pd.Timestamp.now()

    # 7. Export sang Parquet (Silver Layer)
    output_path = 'warehouse/silver/silver_valuation.parquet'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_clean.to_parquet(output_path, index=False)
    logging.info(f"Đã lưu Silver Layer tại: {output_path}")
    
    return df_clean

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    df = pd.read_parquet('warehouse/bronze/bronze_valuation.parquet')
    df_cleaned = clean_financial_data(df)