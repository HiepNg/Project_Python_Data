from faker import Faker
import pandas as pd
import random
 
fake = Faker()
 
 
def gen_brands(n: int = 20) -> pd.DataFrame:
    brands = []
    for i in range(n):
        brands.append({
            "brand_id":i+1,
            "brand_name": fake.company(),
            "country":    fake.country(),
            "created_at": fake.date_time_this_decade(),
        })
    return pd.DataFrame(brands)
 
 
if __name__ == "__main__":
    df = gen_brands()
    print(df)
    print(df.dtypes)