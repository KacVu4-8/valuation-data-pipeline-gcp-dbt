# 🚀 Valuation Data Pipeline - Modern Data Stack (GCP + dbt)

![GCP](https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![BigQuery](https://img.shields.io/badge/BigQuery-669DF6?style=for-the-badge&logo=google-bigquery&logoColor=white)

## 📌 Project Overview
Dự án này là một hệ thống **End-to-End Data Pipeline** chuyên nghiệp, chuyển đổi dữ liệu thẩm định bất động sản từ file thô (Excel/Parquet) thành một hệ thống **Enterprise BI** trên nền tảng Cloud.

Dự án áp dụng kiến trúc **Medallion (Bronze -> Silver -> Gold)** và framework **Modern Data Stack (MDS)** với dbt làm trung tâm.

## 🏗 Architecture
Hệ thống được thiết kế theo mô hình **ELT (Extract - Load - Transform)** hiện đại:
1.  **Extract & Load**: Python xử lý dữ liệu local, đẩy lên **Google Cloud Storage (GCS)** và nạp vào **BigQuery (Bronze)**.
2.  **Transform (dbt)**: 
    *   **Staging**: Làm sạch, ép kiểu và chuẩn hóa dữ liệu.
    *   **Intermediate**: Xử lý logic nghiệp vụ và doanh thu.
    *   **Marts**: Xây dựng mô hình **Star Schema** (Fact & Dimensions) tối ưu cho báo cáo.
3.  **Visualize**: Kết nối trực tiếp vào **Power BI** để xây dựng Executive Dashboards.

## 🛠 Tech Stack
*   **Language**: Python (Pandas, Google Cloud SDK).
*   **Data Warehouse**: Google BigQuery.
*   **Transformation**: dbt-core (BigQuery Adapter).
*   **Orchestration**: Tích hợp trực tiếp dbt vào luồng chạy Python.
*   **BI Tool**: Power BI (Star Schema modeling).

## 💎 Key Features
*   ✅ **Medallion Architecture**: Phân lớp dữ liệu rõ ràng để quản trị và kiểm soát chất lượng.
*   ✅ **Data Quality Testing**: Sử dụng dbt tests (`unique`, `not_null`) để đảm bảo tin cậy 100%.
*   ✅ **Cloud-Native**: Tận dụng sức mạnh của Google Cloud để xử lý dữ liệu lớn.
*   ✅ **Star Schema Modeling**: Thiết kế mô hình dữ liệu chuẩn Kimball giúp báo cáo nhanh và chính xác.

## 📂 Project Structure
```text
├── config/             # Cấu hình GCP & Settings
├── scripts/            # Python ETL logic
├── sql/                # Các truy vấn SQL thô (Legacy)
├── valuation_dbt/      # Toàn bộ dự án dbt (Trái tim của pipeline)
│   ├── models/
│   │   ├── staging/    # Lớp Bronze/Silver
│   │   ├── marts/      # Lớp Gold/Star Schema
├── main.py             # Orchestrator (Luồng chạy chính)
└── README.md
```

## 📈 Dashboard Preview
*(Bạn hãy dán link ảnh Dashboard Power BI của bạn vào đây)*

---
**Author**: Nguyen Khac Vu  
**Role**: Principal Analytics Engineer (Portfolio Project)
