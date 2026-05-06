# Poject3 - Python in Data
Tạo dữ liệu cho hệ thống E-commerce OLTP bằng Python + Faker sau đó load vào PostgreSQL.
## Câu trúc thư mục
<img width="629" height="459" alt="image" src="https://github.com/user-attachments/assets/cbddc979-a1c6-4d46-b5b7-d03ba1d7f8ce" />

## Data schema
<img width="443" height="157" alt="image" src="https://github.com/user-attachments/assets/80530a42-4ce5-4bc0-8e3e-c556dec30cbb" />


## Cách chạy
### Bước 1 — Tạo database
psql -U postgres -c "CREATE DATABASE ecommerce_db;"
### Bước 2 — Cấu hình kết nối
Mở connect.py và sửa thông tin:
DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "dbname":   "ecommerce_db",
    "user":     "postgres",
    "password": "your_password",
}
Test kết nối:
poetry run python src/project3/config.py
### Bước 3 — Chạy pipeline
poetry run python src/project3/create_tables.py
poetry run python src/project3/insert.py# Project_Python_Data
