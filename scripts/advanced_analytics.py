# File: scripts/advanced_analytics.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def analyze_seasonality_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Phân tích xu hướng doanh thu theo tháng (Seasonality)."""
    trend_kpi = df.groupby('thang').agg(
        so_luong_ho_so=('id', 'count'),
        doanh_thu=('doanh_thu', 'sum')
    ).reset_index()

    plt.figure(figsize=(12, 5))
    sns.lineplot(data=trend_kpi, x='thang', y='doanh_thu', marker='o', linewidth=3, color='#c0392b')
    plt.title('XU HƯỚNG DOANH THU THEO THÁNG', fontsize=14, fontweight='bold')
    plt.xlabel('Tháng', fontsize=12)
    plt.ylabel('Doanh Thu', fontsize=12)
    plt.xticks(range(1, 13))
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.fill_between(trend_kpi['thang'], trend_kpi['doanh_thu'], alpha=0.1, color='#c0392b')
    plt.tight_layout()
    plt.savefig('charts/revenue_trend.png', dpi=300)
    plt.close()
    
    return trend_kpi