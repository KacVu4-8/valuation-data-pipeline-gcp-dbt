# File: scripts/exporter.py
import pandas as pd
import logging

def export_business_reports(branch_kpi: pd.DataFrame, cust_kpi: pd.DataFrame, trend_kpi: pd.DataFrame):
    """Xuất tất cả KPIs ra file Excel và CSV cho hệ thống BI/Dashboard."""
    logging.info("Đang xuất báo cáo định dạng Excel và CSV...")
    
    # 1. Xuất Excel nhiều sheet cho Khối Vận hành/Kế toán
    excel_path = 'data/exports/Appraisal_Summary_Report_2025.xlsx'
    with pd.ExcelWriter(excel_path) as writer:
        branch_kpi.to_excel(writer, sheet_name='KPI_Chi_Nhanh', index=False)
        cust_kpi.to_excel(writer, sheet_name='KPI_Khach_Hang', index=False)
        trend_kpi.to_excel(writer, sheet_name='Trend_Theo_Thang', index=False)
        
    # 2. Xuất CSV lẻ cho PowerBI/Tableau
    branch_kpi.to_csv('dashboard_exports/branch_metrics.csv', index=False)
    cust_kpi.to_csv('dashboard_exports/customer_metrics.csv', index=False)
    trend_kpi.to_csv('dashboard_exports/trend_metrics.csv', index=False)
    
    logging.info(f"Xuất báo cáo thành công tại: {excel_path}")