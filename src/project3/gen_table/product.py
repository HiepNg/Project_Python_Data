import random
import pandas as pd
from faker import Faker
 
fake = Faker()
 
 
def gen_products(
    n: int,
    brand_ids: list[int],
    category_ids: list[int],
    seller_ids: list[int],
) -> pd.DataFrame:
    data = []
    for i in range(n):
        price          = round(random.uniform(100_000, 50_000_000), 2)
        discount_price = round(price * random.uniform(0.7, 1.0), 2)
        data.append({
            "product_id":     i+1,
            "product_name":   fake.catch_phrase(),
            "category_id":    random.choice(category_ids),
            "brand_id":       random.choice(brand_ids),
            "seller_id":      random.choice(seller_ids),
            "price":          price,
            "discount_price": discount_price,
            "stock_qty":      random.randint(0, 500),
            "rating":         round(random.uniform(3.0, 5.0), 1),
            "created_at":     fake.date_time_between(start_date="-3y", end_date="now"),
            "is_active":      random.choice([True, False]),
        })
 
    df = pd.DataFrame(data)
 
    df["price"]          = df["price"].astype(float)
    df["discount_price"] = df["discount_price"].astype(float)
    df["stock_qty"]      = df["stock_qty"].astype(int)
    df["rating"]         = df["rating"].astype(float)
    df["is_active"]      = df["is_active"].astype(bool)
 
    return df
 
 
if __name__ == "__main__":
    df = gen_products(
        n=2001,
        brand_ids=list(range(1, 21)),
        category_ids=list(range(1, 16)),
        seller_ids=list(range(1, 26)),
    )
    print(df)
    print(df.dtypes)