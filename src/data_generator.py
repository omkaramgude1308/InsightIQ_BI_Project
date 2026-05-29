import numpy as np
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True)

np.random.seed(42)

regions = ["North", "South", "East", "West", "Central"]
categories = {
    "Electronics": ["Laptop", "Headphones", "Smartwatch", "Camera"],
    "Fashion": ["Sneakers", "Jacket", "Backpack", "Sunglasses"],
    "Home": ["Coffee Maker", "Desk Lamp", "Air Purifier", "Chair"],
    "Beauty": ["Skincare Kit", "Perfume", "Hair Dryer", "Makeup Set"],
}
channels = ["Online", "Retail Store", "Marketplace"]
start_date = pd.Timestamp("2024-01-01")
end_date = pd.Timestamp("2025-12-31")
dates = pd.date_range(start_date, end_date, freq="D")

rows = []
order_id = 10000
for date in dates:
    daily_orders = np.random.poisson(18)
    seasonal = 1.25 if date.month in [11, 12] else 1.0
    for _ in range(int(daily_orders * seasonal)):
        category = np.random.choice(list(categories.keys()), p=[0.32, 0.27, 0.23, 0.18])
        product = np.random.choice(categories[category])
        region = np.random.choice(regions)
        channel = np.random.choice(channels, p=[0.50, 0.25, 0.25])
        quantity = np.random.randint(1, 6)
        base_price = {
            "Electronics": np.random.randint(120, 1100),
            "Fashion": np.random.randint(35, 220),
            "Home": np.random.randint(45, 350),
            "Beauty": np.random.randint(25, 180),
        }[category]
        discount = np.random.choice([0, 0.05, 0.10, 0.15, 0.20], p=[0.45, 0.20, 0.18, 0.12, 0.05])
        revenue = round(quantity * base_price * (1 - discount), 2)
        cost = round(revenue * np.random.uniform(0.52, 0.75), 2)
        profit = round(revenue - cost, 2)
        customer_id = f"C{np.random.randint(1000, 2400)}"
        rows.append([
            order_id, date.date(), customer_id, region, channel, category, product,
            quantity, base_price, discount, revenue, cost, profit
        ])
        order_id += 1

sales = pd.DataFrame(rows, columns=[
    "order_id", "order_date", "customer_id", "region", "channel", "category", "product",
    "quantity", "unit_price", "discount", "revenue", "cost", "profit"
])
sales.to_csv(DATA_DIR / "retail_sales.csv", index=False)

inventory = []
for category, products in categories.items():
    for product in products:
        stock = np.random.randint(20, 350)
        reorder_level = np.random.randint(35, 90)
        supplier_score = round(np.random.uniform(3.5, 5.0), 2)
        inventory.append([category, product, stock, reorder_level, supplier_score])
pd.DataFrame(inventory, columns=["category", "product", "stock", "reorder_level", "supplier_score"]).to_csv(DATA_DIR / "inventory.csv", index=False)

print(f"Generated {len(sales):,} sales records in {DATA_DIR}")
