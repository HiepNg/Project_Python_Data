import random
import pandas as pd
from faker import Faker
from datetime import timedelta
 
fake = Faker()
 
PROMOTION_NAMES = [
    "9.9 Mega Sale", "10.10 Super Sale", "11.11 Singles Day",
    "12.12 Year-End Sale", "Black Friday", "7.7 Mid-Year",
    "1.1 New Year", "Summer Hot Deal", "Back to School", "Brand Day Special",
]
 
PROMOTION_TYPES = ["product", "category", "seller", "flash_sale"]
DISCOUNT_TYPES  = ["percentage", "fixed_amount"]
 
 
def gen_promotions(n: int = 10) -> pd.DataFrame:
    data = []
    for i in range(n):
        discount_type = random.choice(DISCOUNT_TYPES)
        discount_value = (
            round(random.uniform(5, 50), 2)
            if discount_type == "percentage"
            else round(random.choice(range(10_000, 500_001, 10_000)), 2)
        )
        start_date = fake.date_between(start_date="-3y", end_date="today")
        end_date   = start_date + timedelta(days=random.randint(30, 50))
 
        data.append({
            "promotion_id":    i+1,
            "promotion_name":  PROMOTION_NAMES[i % len(PROMOTION_NAMES)],
            "promotion_type":  random.choice(PROMOTION_TYPES),
            "discount_type":   discount_type,
            "discount_value":  discount_value,
            "start_date":      start_date,
            "end_date":        end_date,
        })
 
    df = pd.DataFrame(data)
    df["discount_value"] = df["discount_value"].astype(float)
    return df
 
 
if __name__ == "__main__":
    df = gen_promotions()
    print(df)
    print(df.dtypes)
 