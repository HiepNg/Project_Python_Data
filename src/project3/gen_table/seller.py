import random
import pandas as pd
from faker import Faker
 
fake = Faker()
country = ["Vietnam","Japan","China","Singapore","ThaiLand","United States"]
 
SELLER_TYPES = ["Official", "Marketplace"]
 
 
def gen_sellers(n: int = 25) -> pd.DataFrame:
    sellers = []
    for i in range(n):
        sellers.append(
        {   "seller_id": i+1,
            "seller_name": fake.company(),
            "join_date":   fake.date_between(start_date="-11y", end_date="-1y"),
            "seller_type": random.choice(SELLER_TYPES),
            "rating":      round(random.uniform(3.0, 5.0), 1),
            "country":     "Vietnam",  }
        )
    df = pd.DataFrame(sellers)
    df["rating"] = df["rating"].astype(float)
    return df
 
 
if __name__ == "__main__":
    df = gen_sellers()
    print(df)
    print(df.dtypes)