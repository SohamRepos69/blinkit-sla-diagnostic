import pandas as pd

orders = pd.read_csv("orders_clean.csv")
delivered = orders[orders["status"] == "delivered"]

on_time = (delivered["delivery_minutes"] <= 10).mean() * 100
strict = (delivered["delivery_minutes"] < 10).mean() * 100
exact = (delivered["delivery_minutes"] == 10).sum()

print("Compliance with <= 10:", round(on_time, 2))
print("Compliance with < 10:", round(strict, 2))
print("Orders at exactly 10.0 minutes:", exact)