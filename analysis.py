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
def show_gap(name, segment, other):
    """Print the gap in mean minutes between two groups, with its 95% interval."""
    a, b = segment["delivery_minutes"], other["delivery_minutes"]
    gap = a.mean() - b.mean()
    se = (a.var() / len(a) + b.var() / len(b)) ** 0.5
    print(name, "| gap:", round(gap, 2), "| 95% CI:", round(gap - 1.96 * se, 2), "to", round(gap + 1.96 * se, 2))

evening = delivered["evening"]
whitefield = delivered["cluster"] == "Whitefield"
mumbai = delivered[delivered["city"] == "Mumbai"]
fruit = mumbai["category"] == "Fruits & Vegetables"
ice = delivered["category"] == "Ice Cream & Frozen"
grocery = delivered["category"] == "Grocery & Staples"

print("B5 evidence check")
show_gap("Evening vs other day-parts", delivered[evening], delivered[~evening])
show_gap("Whitefield vs other clusters", delivered[whitefield], delivered[~whitefield])
show_gap("Mumbai Fruits & Veg vs other Mumbai categories", mumbai[fruit], mumbai[~fruit])
show_gap("Ice Cream vs Grocery, all hours", delivered[ice], delivered[grocery])
show_gap("Ice Cream vs Grocery, outside Evening", delivered[ice & ~evening], delivered[grocery & ~evening])
raw = pd.read_csv("orders_raw.csv")
weekly = delivered.groupby(pd.to_datetime(delivered["order_ts"]).dt.strftime("%W"))["on_time"].mean()

print("D2 proof")
print("1 raw rows:", len(raw), "| real orders:", len(orders))
print("2 raw rows spelled exactly 'Mumbai':", ((raw["city"] == "Mumbai") & (raw["status"] == "delivered")).sum(),
      "| all Mumbai:", len(mumbai))
print("3 columns:", list(raw.columns))
print("4 average minutes:", round(delivered["delivery_minutes"].mean(), 2), "| late orders:", delivered["late"].sum())
print("5 customers at 1.0 minute:", list(raw.loc[raw["delivery_minutes"] == 1, "customer_id"].unique()),
      "| fastest real order:", delivered["delivery_minutes"].min())
print("6 drop in points:", round(weekly.iloc[0] - weekly.iloc[-1], 2))
print("7 rider columns:", [c for c in raw.columns if "rider" in c])
print("8 compliance outside Evening:", round(delivered.loc[~evening, "on_time"].mean(), 2),
      "| Whitefield orders:", whitefield.sum())
print("E3 by distance (SQL)")
print(pd.read_sql(open("sql/06_by_distance.sql").read(), con).to_string())
print("Whitefield share of orders over 1.5 km:",
      round((delivered.loc[delivered["distance_km"] > 1.5, "cluster"] == "Whitefield").mean() * 100, 2))