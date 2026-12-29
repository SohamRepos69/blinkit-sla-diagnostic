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
delivered = delivered.copy()
delivered["on_time"] = (delivered["delivery_minutes"] <= 10) * 100
delivered["hour"] = pd.to_datetime(delivered["order_ts"]).dt.hour
delivered["evening"] = delivered["hour"].between(19, 21)

print("B3 by category")
print(delivered.groupby("category")["on_time"].mean().round(2).sort_values())

print("B3 category by city")
print(delivered.pivot_table(index="category", columns="city", values="on_time").round(2))

print("B3 category by evening")
print(delivered.pivot_table(index="category", columns="evening", values="on_time").round(2))
delivered["late"] = delivered["delivery_minutes"] > 10
delivered["day_part"] = pd.cut(delivered["hour"], [6, 10, 14, 18, 21, 23],
                               labels=["Morning", "Midday", "Afternoon", "Evening", "Night"])
late_rate = delivered["late"].mean()
print("Overall late rate:", round(late_rate * 100, 2))

for columns in [["day_part"], ["cluster"], ["city", "category"]]:
    table = delivered.groupby(columns, observed=True)["late"].agg(orders="count", late_orders="sum")
    table["compliance"] = (100 - 100 * table["late_orders"] / table["orders"]).round(2)
    table["excess_late"] = (table["late_orders"] - table["orders"] * late_rate).round(1)
    print("B4 by", columns)
    print(table.sort_values("excess_late", ascending=False).to_string())