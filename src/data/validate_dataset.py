
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Load all datasets
files = {
    file.stem: pd.read_csv(file)
    for file in DATA_DIR.glob("*.csv")
}

# Primary keys
primary_keys = {
    "customers": "customer_id",
    "products": "product_id",
    "suppliers": "supplier_id",
    "sales_orders": "sales_order_id",
    "sales_order_items": "sales_item_id",
    "purchase_orders": "purchase_order_id",
    "inventory_movements": "movement_id",
    "import_orders": "import_order_id",
    "export_orders": "export_order_id",
    "shipments": "shipment_id",
    "exchange_rates": "exchange_rate_id",
    "countries": "country_id"
}

# Foreign key relationships
foreign_keys = {
    "products": [("supplier_id", "suppliers", "supplier_id")],
    "sales_orders": [("customer_id", "customers", "customer_id")],
    "sales_order_items": [
        ("sales_order_id", "sales_orders", "sales_order_id"),
        ("product_id", "products", "product_id")
    ],
    "purchase_orders": [("supplier_id", "suppliers", "supplier_id")],
    "inventory_movements": [("product_id", "products", "product_id")],
    "import_orders": [
        ("supplier_id", "suppliers", "supplier_id"),
        ("product_id", "products", "product_id")
    ],
    "export_orders": [
        ("customer_id", "customers", "customer_id"),
        ("product_id", "products", "product_id")
    ]
}

print("\n========== DATA QUALITY REPORT ==========\n")

total_issues = 0

for name, df in files.items():
    print(f"\nDataset: {name}")
    print("Records:", len(df))

    # Missing values
    missing = int(df.isnull().sum().sum())
    print("Missing values:", missing)
    total_issues += missing

    # Duplicate primary keys
    pk = primary_keys[name]

    duplicates = int(df[pk].duplicated().sum())
    print("Duplicate IDs:", duplicates)
    total_issues += duplicates

    # Foreign key validation
    for column, parent, parent_column in foreign_keys.get(name, []):
        valid_ids = set(files[parent][parent_column].dropna())
        invalid = int((~df[column].isin(valid_ids)).sum())

        print(f"Invalid {column}: {invalid}")
        total_issues += invalid

# Sales line total validation
items = files["sales_order_items"]

incorrect_totals = int(
    (items["line_total_inr"] !=
     items["quantity"] * items["unit_price_inr"]).sum()
)

print("\nIncorrect sales line totals:", incorrect_totals)
total_issues += incorrect_totals

print("\n========== FINAL RESULT ==========")
print("Total datasets:", len(files))
print("Total records:", sum(len(df) for df in files.values()))
print("Total detected issues:", total_issues)

if total_issues == 0:
    print("All basic validation checks passed!")
else:
    print("Issues detected. Review the report above.")
