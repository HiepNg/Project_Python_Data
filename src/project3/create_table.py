import os
from connect import get_connection
 
 
def create_tables():

    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, "r", encoding="utf-8") as f:
        sql = f.read()
 
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        print("Tạo bảng thành công!")
        
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        tables = [row[0] for row in cur.fetchall()]
        print(f"Các bảng đã tạo: {tables}")
        cur.close()
    except Exception as e:
        conn.rollback()
        print(f"Lỗi khi tạo bảng: {e}")
    finally:
        conn.close()
 
 
if __name__ == "__main__":
    create_tables()
 