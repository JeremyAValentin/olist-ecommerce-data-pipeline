import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    db_name = os.getenv("DB_NAME", "ecommerce_db")
    user = os.getenv("DB_USER", os.getenv("USER", "postgres"))
    password = os.getenv("DB_PASSWORD", "")

    if password:
        url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db_name}"
    else:
        url = f"postgresql+psycopg2://{user}@{host}:{port}/{db_name}"
    return create_engine(url)


def run_etl():
    engine = get_engine()

    customers = pd.read_csv("data/raw/customers.csv").drop_duplicates(subset=["customer_id"])
    customers["customer_zip_code_prefix"] = customers["customer_zip_code_prefix"].astype(str)

    orders = pd.read_csv("data/raw/orders.csv").drop_duplicates(subset=["order_id"])
    timestamp_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for col in timestamp_cols:
        orders[col] = pd.to_datetime(orders[col], errors="coerce")
    orders = orders[orders["customer_id"].isin(customers["customer_id"])]

    order_items = pd.read_csv("data/raw/order_items.csv").drop_duplicates(
        subset=["order_id", "order_item_id"]
    )
    order_items["shipping_limit_date"] = pd.to_datetime(
        order_items["shipping_limit_date"], errors="coerce"
    )
    order_items = order_items[order_items["order_id"].isin(orders["order_id"])]
    order_items = order_items[order_items["price"] >= 0]

    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE order_items, orders, customers RESTART IDENTITY CASCADE;"))

    customers.to_sql("customers", engine, if_exists="append", index=False, method="multi", chunksize=5000)
    orders.to_sql("orders", engine, if_exists="append", index=False, method="multi", chunksize=5000)
    order_items.to_sql("order_items", engine, if_exists="append", index=False, method="multi", chunksize=5000)

    print(f"Loaded customers: {len(customers):,}")
    print(f"Loaded orders: {len(orders):,}")
    print(f"Loaded order_items: {len(order_items):,}")


if __name__ == "__main__":
    run_etl()
