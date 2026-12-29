import pandas as pd

raw = pd.read_csv("orders_raw.csv")
print("Raw rows:", len(raw))
print(raw["city"].value_counts())

no_dups = raw.drop_duplicates()
print("After removing duplicates:", len(no_dups))

clean = no_dups[no_dups["customer_id"] != "test_01"]
print("After removing test records:", len(clean))

stores = pd.read_csv("dark_stores.csv")

clean = clean.drop(columns="city")
clean = clean.merge(stores, on="store_id", how="left")
print(clean["city"].value_counts())
print("Duplicates removed:", len(raw) - len(no_dups))
print("Cancelled:", (clean["status"] == "cancelled").sum())
print("Delivered:", (clean["status"] == "delivered").sum())
print("Test records removed:", len(no_dups) - len(clean))
clean.to_csv("orders_clean.csv", index=False)