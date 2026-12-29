import sqlite3
import pandas as pd

orders = pd.read_csv("orders_clean.csv")
delivered = orders[orders["status"] == "delivered"]

on_time = (delivered["delivery_minutes"] <= 10).mean() * 100
strict = (delivered["delivery_minutes"] < 10).mean() * 100
exact = (delivered["delivery_minutes"] == 10).sum()

print("Compliance with <= 10:", round(on_time, 2))
print("Compliance with < 10:", round(strict, 2))
print("Orders at exactly 10.0 minutes:", exact)

con = sqlite3.connect(":memory:")
orders.to_sql("orders_clean", con, index=False)

print("A3 overall (SQL)")
print(pd.read_sql(open("sql/01_overall.sql").read(), con))

print("A3 by city (SQL)")
print(pd.read_sql(open("sql/02_by_city.sql").read(), con))

print("A3 by city (pandas)")
on_time_flag = delivered["delivery_minutes"] <= 10
print((on_time_flag.groupby(delivered["city"]).mean() * 100).round(2))
print("A3 by week (SQL)")
print(pd.read_sql(open("sql/03_by_week.sql").read(), con))
print("B1 by time of day (SQL)")
print(pd.read_sql(open("sql/04_by_daypart.sql").read(), con))
print("B2 by cluster (SQL)")
print(pd.read_sql(open("sql/05_by_cluster.sql").read(), con))