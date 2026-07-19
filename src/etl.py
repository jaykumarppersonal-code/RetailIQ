import pandas as pd
from sqlalchemy import create_engine


RAW_FILE_PATH = "D:/Data-Analytics-Portfolio/RetailIQ/data/raw/rawsuperstore.csv"
DATABASE_URL = "postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5434/retailiq"

def load_data():
    return pd.read_csv(RAW_FILE_PATH, encoding="latin1")


def clean_data(df):
    df = df.rename(columns={
        "Row ID": "row_id",
        "Order ID": "order_id",
        "Order Date": "order_date",
        "Ship Date": "ship_date",
        "Ship Mode": "ship_mode",
        "Customer ID": "customer_id",
        "Customer Name": "customer_name",
        "Segment": "segment",
        "Country": "country",
        "City": "city",
        "State": "state",
        "Postal Code": "postal_code",
        "Region": "region",
        "Product ID": "product_id",
        "Category": "category",
        "Sub-Category": "sub_category",
        "Product Name": "product_name",
        "Sales": "sales",
        "Quantity": "quantity",
        "Discount": "discount",
        "Profit": "profit"
    })

    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])

    df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days
    df["profit_margin"] = df["profit"] / df["sales"]
    df["revenue_category"] = pd.cut(
        df["sales"],
        bins=[0, 50, 200, 1000, 10000, 30000],
        labels=["Low", "Medium", "High", "Very High", "Enterprise"]
    )
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    return df


def upload_to_postgres(df):
    engine = create_engine(DATABASE_URL)

    df.to_sql(
        name="retail_orders",
        con=engine,
        if_exists="replace",
        index=False
    )


if __name__ == "__main__":
    print("Starting RetailIQ ETL pipeline...")

    df = load_data()
    print(f"Loaded {len(df)} rows")

    df = clean_data(df)
    print("Data cleaned successfully")

    upload_to_postgres(df)
    print("Data uploaded to PostgreSQL successfully")