import duckdb
import logging
import os
import glob
import pandas as pd

def run_sql_pipeline(db_path='warehouse/valuation_dwh.duckdb'):
    """Chạy chuỗi các câu lệnh SQL để dựng DWH và tính toán."""
    logging.info("Bắt đầu thực thi SQL Pipeline...")
    
    # Tạo thư mục chứa db nếu chưa có
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    os.makedirs('data/exports', exist_ok=True)
    
    # Kết nối DuckDB (lưu vào ổ cứng để sau này dễ truy vấn)
    con = duckdb.connect(db_path)
    
    # Các file SQL cần chạy theo thứ tự Medallion
    sql_files = [
        'sql/silver/stg_valuation.sql',
        'sql/gold/dim_tables.sql',
        'sql/gold/fact_valuation_merge.sql',
        'sql/marts/mart_sales_dashboard.sql',
        'sql/analytics/branch_performance.sql'
    ]
    
    # 1. Chạy các file Data Quality Tests trước khi chạy fact
    test_files = glob.glob('tests/*.sql')
    for test_file in test_files:
        logging.info(f"Đang chạy Data Quality Test: {test_file}")
        with open(test_file, 'r', encoding='utf-8') as f:
            test_sql = f.read()
        
        # Test file runs on silver/stg_valuation. Wait, stg_valuation needs to be created first!
        # Mạch logic: Tạo Staging -> Chạy Test -> Nếu Pass -> Chạy Gold/Marts.
    
    # 1. Thực thi Silver Layer (Staging) trước để có dữ liệu chạy Test
    silver_script = 'sql/silver/stg_valuation.sql'
    if os.path.exists(silver_script):
        logging.info(f"Đang tạo Silver Layer: {silver_script}")
        with open(silver_script, 'r', encoding='utf-8') as f:
            con.execute(f.read())
    
    # 2. Chạy Data Quality Tests (Circuit Breaker)
    test_files = glob.glob('tests/*.sql')
    for test_file in test_files:
        logging.info(f"Đang chạy DQ Test: {test_file}")
        with open(test_file, 'r', encoding='utf-8') as f:
            test_sql = f.read()
        
        # Chạy từng câu query trong file test
        test_queries = [q.strip() for q in test_sql.split(';') if q.strip()]
        for query in test_queries:
            res_df = con.execute(query).df()
            if not res_df.empty:
                logging.error(f"❌ DQ TEST THẤT BẠI tại {test_file}!")
                logging.error(f"Dữ liệu vi phạm:\n{res_df.head()}")
                con.close()
                raise ValueError(f"Data Quality Circuit Breaker: Test {test_file} failed with {len(res_df)} violations.")
    
    logging.info("✅ Tất cả DQ Tests vượt qua. Tiếp tục load Gold & Marts...")

    # 3. Chạy các file SQL còn lại (Gold -> Marts -> Analytics)
    remaining_files = [
        'sql/gold/dim_tables.sql',
        'sql/gold/fact_valuation_merge.sql',
        'sql/marts/mart_sales_dashboard.sql',
        'sql/analytics/branch_performance.sql'
    ]
    
    for file_path in remaining_files:
        if not os.path.exists(file_path):
            logging.warning(f"Không tìm thấy file: {file_path}")
            continue
            
        logging.info(f"Đang chạy file: {file_path}")
        with open(file_path, 'r', encoding='utf-8') as f:
            sql_script = f.read()
            
        try:
            queries = [q.strip() for q in sql_script.split(';') if q.strip()]
            for idx, query in enumerate(queries):
                con.execute(query)
                
                if query.upper().startswith('SELECT') or query.upper().startswith('WITH'):
                    result_df = con.df()
                    if not result_df.empty:
                        base_name = os.path.basename(file_path).replace('.sql', '.csv')
                        if len(queries) > 1:
                            base_name = base_name.replace('.csv', f'_{idx+1}.csv')
                            
                        export_path = f"data/exports/{base_name}"
                        result_df.to_csv(export_path, index=False, encoding='utf-8-sig')
                        logging.info(f"  -> Đã lưu kết quả ra: {export_path}")
        except Exception as e:
            logging.error(f"Lỗi khi chạy {file_path}: {e}")
            con.close()
            raise e
            
    con.close()
    logging.info("🚀 Hoàn tất SQL Pipeline.")

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    run_sql_pipeline()
