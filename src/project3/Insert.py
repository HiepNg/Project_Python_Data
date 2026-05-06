from psycopg2.extras import execute_values
import pandas as pd
import numpy as np
from connect import get_connection
from gen_table.brand             import gen_brands
from gen_table.category          import gen_categories
from gen_table.seller            import gen_sellers
from gen_table.product           import gen_products
from gen_table.promotion         import gen_promotions
from gen_table.promotion_product import gen_promo_products
  
def insert_df(cur, table: str, id_col: str, df, columns: list[str]) -> list[int]:
    def convert(v):
        if pd.isna(v):
            return None
        if isinstance(v, (np.integer)):
            return int(v)
        if isinstance(v, (np.floating)):
            return float(v)
        if isinstance(v, (np.bool_)):
            return bool(v)
        return v

    values = [
        tuple(convert(v) for v in row)
        for row in df[columns].itertuples(index=False, name=None)
    ]

    sql = f"""
        INSERT INTO "{table}" ({", ".join(columns)})
        VALUES %s
        RETURNING {id_col};
    """
    execute_values(cur, sql, values)
    return [row[0] for row in cur.fetchall()]
 
 
def insert_brands(cur) -> list[int]:
    print("  Generating brands...", end=" ")
    df  = gen_brands(20)
    ids = insert_df(cur, "brand", "brand_id", df,
                    ["brand_name", "country", "created_at"])
    print(f"{len(ids)} rows inserted.")
    return ids
 
 
def insert_categories(cur) -> list[int]:
    print("  Generating categories...", end=" ")
    df = gen_categories()
 
    parents  = df[df["level"] == 1].copy()
    children = df[df["level"] == 2].copy()
 
    parent_real_ids = insert_df(cur, "category", "category_id", parents,
                                ["category_name", "parent_category_id", "level", "created_at"])
 
    temp_to_real = dict(zip(parents["category_id"].tolist(), parent_real_ids))
 
    children["parent_category_id"] = children["parent_category_id"].map(temp_to_real)
 
    child_real_ids = insert_df(cur, "category", "category_id", children,
                               ["category_name", "parent_category_id", "level", "created_at"])
 
    all_ids = parent_real_ids + child_real_ids
    print(f"{len(all_ids)} rows inserted.")
    return all_ids
 
 
def insert_sellers(cur) -> list[int]:
    print("  Generating sellers...", end=" ")
    df  = gen_sellers(25)
    ids = insert_df(cur, "seller", "seller_id", df,
                    ["seller_name", "join_date", "seller_type", "rating", "country"])
    print(f"{len(ids)} rows inserted.")
    return ids
 
 
def insert_products(cur, brand_ids, category_ids, seller_ids) -> list[int]:
    print("  Generating products (2000 rows)...", end=" ")
    df  = gen_products(2000, brand_ids, category_ids, seller_ids)
    ids = insert_df(cur, "product", "product_id", df,
                    ["product_name", "category_id", "brand_id", "seller_id",
                     "price", "discount_price", "stock_qty", "rating",
                     "created_at", "is_active"])
    print(f"{len(ids)} rows inserted.")
    return ids
 
 
def insert_promotions(cur) -> list[int]:
    print("  Generating promotions...", end=" ")
    df  = gen_promotions(10)
    ids = insert_df(cur, "promotion", "promotion_id", df,
                    ["promotion_name", "promotion_type", "discount_type",
                     "discount_value", "start_date", "end_date"])
    print(f"{len(ids)} rows inserted.")
    return ids
 
 
def insert_promo_products(cur, promotion_ids, product_ids):
    print("  Generating promotion_product (100 rows)...", end=" ")
    df  = gen_promo_products(100, promotion_ids, product_ids)
    ids = insert_df(cur, "promotion_product", "promo_product_id", df,
                    ["promotion_id", "product_id", "created_at"])
    print(f"{len(ids)} rows inserted.")
 
 
 
def run():
    print("Bắt đầu insert data...")
    print("=" * 50)
 
    conn = get_connection()
    try:
        cur = conn.cursor()
 
        brand_ids    = insert_brands(cur)
        category_ids = insert_categories(cur)
        seller_ids   = insert_sellers(cur)
        product_ids  = insert_products(cur, brand_ids, category_ids, seller_ids)
        promo_ids    = insert_promotions(cur)
        insert_promo_products(cur, promo_ids, product_ids)
 
        conn.commit()
        print("=" * 50)
        print("Hoàn tất!")
        print(f"  brands     : {len(brand_ids)}")
        print(f"  categories : {len(category_ids)}")
        print(f"  sellers    : {len(seller_ids)}")
        print(f"  products   : {len(product_ids)}")
        print(f"  promotions : {len(promo_ids)}")
        print("=" * 50)
 
        cur.close()
    except Exception as e:
        conn.rollback()
        print(f"\nLỗi — đã rollback: {e}")
        raise
    finally:
        conn.close()
 
 
if __name__ == "__main__":
    run()
 