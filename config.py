from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "ecommerce.db"
LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"

DATA_FILES = {
    "customers": "customers.csv",
    "customer_reviews": "customer_reviews.csv",
    "marketing_campaigns": "marketing_campaigns.csv",
    "orders": "orders.csv",
    "order_items": "order_items.csv",
    "payments": "payments.csv",
    "products": "products.csv",
    "returns": "returns.csv",
    "shipments": "shipments.csv",
}

PRIMARY_KEYS = {
    "customers": "customer_id",
    "products": "product_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "payments": "payment_id",
    "shipments": "shipment_id",
    "returns": "return_id",
    "customer_reviews": "review_id",
    "marketing_campaigns": "campaign_id",
}

FOREIGN_KEYS = [
    ("orders", "customer_id", "customers", "customer_id"),
    ("orders", "campaign_id", "marketing_campaigns", "campaign_id"),
    ("order_items", "order_id", "orders", "order_id"),
    ("order_items", "product_id", "products", "product_id"),
    ("payments", "order_id", "orders", "order_id"),
    ("shipments", "order_id", "orders", "order_id"),
    ("returns", "order_id", "orders", "order_id"),
    ("returns", "customer_id", "customers", "customer_id"),
    ("returns", "product_id", "products", "product_id"),
    ("customer_reviews", "order_id", "orders", "order_id"),
    ("customer_reviews", "customer_id", "customers", "customer_id"),
    ("customer_reviews", "product_id", "products", "product_id"),
]
