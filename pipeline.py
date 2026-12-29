import pandas as pd

RAW_FILE = "orders_raw.csv"


def clean(raw, stores):
    """Remove duplicates and test records, and take city and cluster from the stores file."""
    orders = raw.drop_duplicates()
    orders = orders[orders["customer_id"] != "test_01"]
    orders = orders.drop(columns="city")
    return orders.merge(stores, on="store_id", how="left")


def check(raw, clean):
    """Print the reconciliation table."""
    duplicates = raw.duplicated().sum()
    print("Raw rows:", len(raw))
    print("Duplicates removed:", duplicates)
    print("Test records removed:", len(raw) - duplicates - len(clean))
    print("Clean rows:", len(clean))
    print("Cancelled:", (clean["status"] == "cancelled").sum())
    print("Delivered:", (clean["status"] == "delivered").sum())


def summarize(clean):
    """Print overall compliance, compliance by city and the worst cluster."""
    delivered = clean[clean["status"] == "delivered"]
    on_time = (delivered["delivery_minutes"] <= 10) * 100
    by_cluster = on_time.groupby(delivered["cluster"]).mean()
    print("Overall compliance:", round(on_time.mean(), 2))
    print(on_time.groupby(delivered["city"]).mean().round(2).to_string())
    print("Worst cluster:", by_cluster.idxmin(), round(by_cluster.min(), 2))


if __name__ == "__main__":
    raw_orders = pd.read_csv(RAW_FILE)
    clean_orders = clean(raw_orders, pd.read_csv("dark_stores.csv"))
    check(raw_orders, clean_orders)
    summarize(clean_orders)