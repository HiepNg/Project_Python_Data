import random
import pandas as pd
from faker import Faker
 
fake = Faker()
 
 
def gen_promo_products(
    n: int,
    promotion_ids: list[int],
    product_ids: list[int],
) -> pd.DataFrame:
    seen   = set()
    rows   = []
    max_possible = len(promotion_ids) * len(product_ids)
    target = min(n, max_possible)
    attempts = 0
 
    while len(rows) < target and attempts < target * 10:
        pair = (random.choice(promotion_ids), random.choice(product_ids))
        if pair not in seen:
            seen.add(pair)
            rows.append({
                "promo_product_id": attempts+1,
                "promotion_id":     pair[0],
                "product_id":       pair[1],
                "created_at":       fake.date_time_this_year(),
            })
        attempts += 1
 
    df = pd.DataFrame(rows)
    return df
 
 
if __name__ == "__main__":
    df = gen_promo_products(
        n=100,
        promotion_ids=list(range(1, 11)),
        product_ids=list(range(1, 2001)),
    )
    print(df)
    print(df.dtypes)
