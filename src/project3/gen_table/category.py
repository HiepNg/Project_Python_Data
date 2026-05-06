import pandas as pd
from faker import Faker
 
fake = Faker()
 
PARENT_CATEGORIES = [
    "Electronics",
    "Fashion",
    "Home & Living",
    "Sports & Outdoors",
    "Jewelry"
]
 
CHILD_CATEGORIES = {
    "Electronics":       ["Mobile Phones", "Laptops","Camera"],
    "Fashion":           ["Men's Clothing", "Women's Clothing"],
    "Home & Living":     ["Kitchen", "Furniture"],
    "Sports & Outdoors": ["Gym Equipment"],
    "Jewelry":           ["Ring", "Earrings"]
}
 
 
def gen_categories() -> pd.DataFrame:
    rows = []
    temp_id = 1
 
    # Level 1 — parent
    parent_id_map = {}
    for name in PARENT_CATEGORIES:
        rows.append({
            "category_id":           temp_id,
            "category_name":      name,
            "parent_category_id": None,
            "level":              1,
            "created_at":         fake.date_time_this_year(),
        })
        parent_id_map[name] = temp_id
        temp_id += 1
 
    # Level 2 — child
    for parent_name, children in CHILD_CATEGORIES.items():
        for child_name in children:
            rows.append({
                "category_id":           temp_id,
                "category_name":      child_name,
                "parent_category_id": 5,
                "level":              2,
                "created_at":         fake.date_time_this_year(),
            })
            temp_id += 1
 
    df = pd.DataFrame(rows)

    df["level"]              = df["level"].astype("Int64")
    df["parent_category_id"] = df["parent_category_id"].astype("Int64")  
    return df
 
 
if __name__ == "__main__":
    df = gen_categories()
    df = df.where(pd.notnull(df), None)
    print(df)
    print(df.dtypes)