# Poject3 - Python in Data
Tạo dữ liệu cho hệ thống E-commerce OLTP bằng Python + Faker sau đó load vào PostgreSQL.
## Câu trúc thư mục
 Project3/
├── src/
│   └── project3/
│       ├── gen_table/
│       │   ├── __pycache__/
│       │   ├── brand.py
│       │   ├── category.py
│       │   ├── product.py
│       │   ├── promotion_product.py
│       │   ├── promotion.py
│       │   └── seller.py
│       ├── connect.py
│       ├── create_table.py
│       ├── Insert.py
│       └── schema.sql
├── tests/
│   └── __init__.py
├── poetry.lock
├── pyproject.toml
├── README.md
## Data schema
brand ──────────────┐
                    ▼
category ───────► product ◄─── seller
                    │
                    ▼
promotion ──► promotion_product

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
