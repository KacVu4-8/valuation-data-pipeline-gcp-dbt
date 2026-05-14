# File: scripts/metrics_engine.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import logging

def analyze_branch_kpi(df: pd.DataFrame) -> pd.DataFrame:
    """Phân tích hiệu suất theo Chi nhánh / Trụ sở."""
    branch_kpi = df.groupby('chi_nhanh_tru_so').agg(
        so_luong_ho_so=('id', 'count'),
        tong_doanh_thu=('doanh_thu', 'sum')
    ).sort_values(by='tong_doanh_thu', ascending=False).reset_index()

    # Visualization
    plt.figure(figsize=(12, 6))
    sns.barplot(data=branch_kpi, x='tong_doanh_thu', y='chi_nhanh_tru_so', hue='chi_nhanh_tru_so', palette='viridis', legend=False)
    plt.title('BÁO CÁO DOANH THU THEO CHI NHÁNH', fontsize=14, fontweight='bold')
    plt.xlabel('Doanh thu (VNĐ)', fontsize=12)
    plt.ylabel('Đơn vị kinh doanh', fontsize=12)
    plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,} Tỷ".format(int(x/1e9))))
    plt.tight_layout()
    plt.savefig('charts/branch_revenue_ranking.png', dpi=300)
    plt.close() # Đóng plot để giải phóng bộ nhớ
    
    return branch_kpi

def analyze_customer_segment(df: pd.DataFrame) -> pd.DataFrame:
    """Phân tích phân khúc khách hàng."""
    cust_kpi = df.groupby('loai_khach_hang').agg(
        so_luong=('id', 'count'),
        doanh_thu=('doanh_thu', 'sum')
    ).sort_values(by='doanh_thu', ascending=False)
    
    # Visualization
    plt.figure(figsize=(8, 8))
    plt.pie(cust_kpi['doanh_thu'], labels=cust_kpi.index, autopct='%1.1f%%', 
            startangle=140, colors=sns.color_palette('pastel'))
    plt.title('TỶ TRỌNG DOANH THU THEO LOẠI KHÁCH HÀNG', fontweight='bold')
    plt.savefig('charts/customer_revenue_contribution.png', dpi=300)
    plt.close()
    
    return cust_kpi.reset_index()