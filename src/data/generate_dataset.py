import pandas as pd
import numpy as np
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Dataset output directory
OUTPUT_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Random seed for reproducibility
np.random.seed(42)

print("AI Retail Business Intelligence")
print("Dataset generation started...")
print(f"Output folder: {OUTPUT_DIR}")
# Generate Customers Dataset

customer_count = 500

countries = [
    "India", "Germany", "USA", "UK", "UAE",
    "Japan", "France", "Australia", "Canada", "Singapore"
]

customer_types = ["Retail", "Wholesale", "Online", "Import-Export"]

customers = pd.DataFrame({
    "customer_id": [f"CUST{i:04d}" for i in range(1, customer_count + 1)],
    "customer_name": [f"Customer_{i}" for i in range(1, customer_count + 1)],
    "customer_type": np.random.choice(customer_types, customer_count),
    "country": np.random.choice(countries, customer_count),
    "city": np.random.choice(
        ["Nagpur", "Mumbai", "Delhi", "Berlin", "London",
         "Dubai", "Tokyo", "Paris", "Toronto", "Sydney"],
        customer_count
    ),
    "email": [f"customer{i}@example.com" for i in range(1, customer_count + 1)],
    "registration_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            customer_count
        )
    )
})

# Save CSV file
customers.to_csv(OUTPUT_DIR / "customers.csv", index=False)

print("Customers dataset generated successfully!")
print("Total customers:", len(customers))
 # Generate Products Dataset

product_count = 100

categories = [
    "Food & Agricultural Products",
    "Electronics & Accessories",
    "Clothing & Textiles",
    "Household Products"
]

products = pd.DataFrame({
    "product_id": [f"PROD{i:04d}" for i in range(1, product_count + 1)],

    "product_name": [
        f"Product_{i}" for i in range(1, product_count + 1)
    ],

    "category": np.random.choice(categories, product_count),

    "unit_cost_inr": np.random.randint(100, 10001, product_count),

    "selling_price_inr": np.random.randint(200, 15001, product_count),

    "reorder_level": np.random.randint(10, 101, product_count),

    "origin_country": np.random.choice(
        ["India", "China", "Germany", "USA", "Japan", "UAE"],
        product_count
    ),

    "supplier_id": [
        f"SUP{i:04d}" for i in np.random.randint(1, 31, product_count)
    ]
})

# Save CSV file
products.to_csv(OUTPUT_DIR / "products.csv", index=False)

print("Products dataset generated successfully!")
print("Total products:", len(products))
# Generate Suppliers Dataset

supplier_count = 30

suppliers = pd.DataFrame({
    "supplier_id": [
        f"SUP{i:04d}" for i in range(1, supplier_count + 1)
    ],

    "supplier_name": [
        f"Supplier_{i}" for i in range(1, supplier_count + 1)
    ],

    "country": np.random.choice(
        ["India", "China", "Germany", "USA", "Japan", "UAE"],
        supplier_count
    ),

    "supplier_type": np.random.choice(
        ["Domestic", "International"],
        supplier_count
    ),

    "rating": np.round(
        np.random.uniform(2.5, 5.0, supplier_count), 1
    ),

    "payment_terms": np.random.choice(
        ["Advance", "Net 15", "Net 30", "Net 45"],
        supplier_count
    )
})

# Save CSV file
suppliers.to_csv(OUTPUT_DIR / "suppliers.csv", index=False)

print("Suppliers dataset generated successfully!")
print("Total suppliers:", len(suppliers))
# Generate Sales Orders Dataset

sales_order_count = 3000

sales_orders = pd.DataFrame({
    "sales_order_id": [
        f"SO{i:05d}" for i in range(1, sales_order_count + 1)
    ],

    "customer_id": np.random.choice(
        customers["customer_id"], sales_order_count
    ),

    "order_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            sales_order_count
        )
    ),

    "sales_channel": np.random.choice(
        ["Retail", "Wholesale", "Online", "Export"],
        sales_order_count
    ),

    "order_status": np.random.choice(
        ["Completed", "Pending", "Cancelled", "Shipped"],
        sales_order_count,
        p=[0.65, 0.10, 0.05, 0.20]
    ),

    "currency": np.random.choice(
        ["INR", "USD", "EUR", "GBP", "AED", "JPY"],
        sales_order_count,
        p=[0.60, 0.10, 0.10, 0.05, 0.10, 0.05]
    )
})

# Save CSV file
sales_orders.to_csv(
    OUTPUT_DIR / "sales_orders.csv", index=False
)

print("Sales Orders dataset generated successfully!")
print("Total sales orders:", len(sales_orders))
# Generate Sales Order Items Dataset

sales_item_count = 6000

sales_order_items = pd.DataFrame({
    "sales_item_id": [
        f"ITEM{i:06d}" for i in range(1, sales_item_count + 1)
    ],

    "sales_order_id": np.random.choice(
        sales_orders["sales_order_id"], sales_item_count
    ),

    "product_id": np.random.choice(
        products["product_id"], sales_item_count
    ),

    "quantity": np.random.randint(1, 51, sales_item_count),

    "unit_price_inr": np.random.randint(200, 15001, sales_item_count)
})

sales_order_items["line_total_inr"] = (
    sales_order_items["quantity"] *
    sales_order_items["unit_price_inr"]
)

# Save CSV file
sales_order_items.to_csv(
    OUTPUT_DIR / "sales_order_items.csv", index=False
)

print("Sales Order Items dataset generated successfully!")
print("Total sales items:", len(sales_order_items))
# Generate Purchase Orders Dataset

purchase_order_count = 500

purchase_dates = pd.to_datetime(
    np.random.choice(
        pd.date_range("2025-01-01", "2026-10-31"),
        purchase_order_count
    )
)

purchase_orders = pd.DataFrame({
    "purchase_order_id": [
        f"PO{i:05d}" for i in range(1, purchase_order_count + 1)
    ],

    "supplier_id": np.random.choice(
        suppliers["supplier_id"], purchase_order_count
    ),

    "order_date": purchase_dates,

    "expected_delivery_date": (
        purchase_dates +
        pd.to_timedelta(
            np.random.randint(3, 31, purchase_order_count),
            unit="D"
        )
    ),

    "currency": np.random.choice(
        ["INR", "USD", "EUR", "GBP", "AED", "JPY"],
        purchase_order_count
    ),

    "order_status": np.random.choice(
        ["Completed", "Pending", "In Transit", "Cancelled"],
        purchase_order_count
    ),

    "total_amount": np.random.randint(
        10000, 500001, purchase_order_count
    )
})

# Save CSV file
purchase_orders.to_csv(
    OUTPUT_DIR / "purchase_orders.csv", index=False
)

print("Purchase Orders dataset generated successfully!")
print("Total purchase orders:", len(purchase_orders))
# Generate Inventory Movements Dataset

movement_count = 5000

inventory_movements = pd.DataFrame({
    "movement_id": [
        f"IM{i:06d}" for i in range(1, movement_count + 1)
    ],
    "product_id": np.random.choice(
        products["product_id"], movement_count
    ),
    "movement_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            movement_count
        )
    ),
    "movement_type": np.random.choice(
        ["Stock In", "Stock Out", "Damaged", "Returned"],
        movement_count
    ),
    "quantity": np.random.randint(1, 101, movement_count),
    "reference_type": np.random.choice(
        ["Purchase", "Sale", "Return", "Adjustment"],
        movement_count
    )
})

inventory_movements.to_csv(
    OUTPUT_DIR / "inventory_movements.csv", index=False
)

print("Inventory Movements dataset generated successfully!")
print("Total inventory movements:", len(inventory_movements))
# Generate Import Orders Dataset

import_order_count = 200

import_orders = pd.DataFrame({
    "import_order_id": [
        f"IMP{i:05d}" for i in range(1, import_order_count + 1)
    ],
    "supplier_id": np.random.choice(
        suppliers["supplier_id"], import_order_count
    ),
    "product_id": np.random.choice(
        products["product_id"], import_order_count
    ),
    "import_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            import_order_count
        )
    ),
    "origin_country": np.random.choice(
        ["China", "Germany", "USA", "Japan", "UAE", "UK"],
        import_order_count
    ),
    "destination_country": "India",
    "currency": np.random.choice(
        ["USD", "EUR", "GBP", "AED", "JPY"],
        import_order_count
    ),
    "quantity": np.random.randint(10, 501, import_order_count),
    "product_cost_inr": np.random.randint(
        10000, 200001, import_order_count
    ),
    "shipping_cost_inr": np.random.randint(
        2000, 20001, import_order_count
    ),
    "customs_duty_inr": np.random.randint(
        1000, 30001, import_order_count
    ),
    "import_status": np.random.choice(
        ["Completed", "In Transit", "Pending", "Cancelled"],
        import_order_count
    )
})

import_orders["total_landed_cost_inr"] = (
    import_orders["product_cost_inr"]
    + import_orders["shipping_cost_inr"]
    + import_orders["customs_duty_inr"]
)

import_orders.to_csv(
    OUTPUT_DIR / "import_orders.csv", index=False
)

print("Import Orders dataset generated successfully!")
print("Total import orders:", len(import_orders))
# Generate Export Orders Dataset

export_order_count = 200

export_orders = pd.DataFrame({
    "export_order_id": [
        f"EXP{i:05d}" for i in range(1, export_order_count + 1)
    ],
    "customer_id": np.random.choice(
        customers["customer_id"], export_order_count
    ),
    "product_id": np.random.choice(
        products["product_id"], export_order_count
    ),
    "export_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            export_order_count
        )
    ),
    "destination_country": np.random.choice(
        ["USA", "Germany", "UK", "UAE", "Japan", "France"],
        export_order_count
    ),
    "currency": np.random.choice(
        ["USD", "EUR", "GBP", "AED", "JPY"],
        export_order_count
    ),
    "quantity": np.random.randint(10, 501, export_order_count),
    "sales_amount_inr": np.random.randint(
        20000, 300001, export_order_count
    ),
    "shipping_cost_inr": np.random.randint(
        2000, 25001, export_order_count
    ),
    "export_status": np.random.choice(
        ["Completed", "In Transit", "Pending", "Cancelled"],
        export_order_count
    )
})

export_orders.to_csv(
    OUTPUT_DIR / "export_orders.csv", index=False
)

print("Export Orders dataset generated successfully!")
print("Total export orders:", len(export_orders))
# Generate Shipments Dataset

shipment_count = 500

shipments = pd.DataFrame({
    "shipment_id": [
        f"SHIP{i:05d}" for i in range(1, shipment_count + 1)
    ],
    "shipment_type": np.random.choice(
        ["Import", "Export", "Domestic"], shipment_count
    ),
    "origin_country": np.random.choice(
        ["India", "China", "Germany", "USA", "UAE"], shipment_count
    ),
    "destination_country": np.random.choice(
        ["India", "USA", "Germany", "UK", "Japan", "UAE"],
        shipment_count
    ),
    "shipment_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            shipment_count
        )
    ),
    "delivery_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-05", "2026-11-15"),
            shipment_count
        )
    ),
    "shipping_cost_inr": np.random.randint(
        2000, 50001, shipment_count
    ),
    "shipment_status": np.random.choice(
        ["Delivered", "In Transit", "Delayed", "Pending"],
        shipment_count
    ),
    "transport_mode": np.random.choice(
        ["Air", "Sea", "Road", "Rail"], shipment_count
    )
})

shipments.to_csv(
    OUTPUT_DIR / "shipments.csv", index=False
)

print("Shipments dataset generated successfully!")
print("Total shipments:", len(shipments))
# Generate Exchange Rates Dataset

exchange_rate_count = 700

exchange_rates = pd.DataFrame({
    "exchange_rate_id": [
        f"FX{i:05d}" for i in range(1, exchange_rate_count + 1)
    ],
    "rate_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2025-01-01", "2026-10-31"),
            exchange_rate_count
        )
    ),
    "currency": np.random.choice(
        ["USD", "EUR", "GBP", "AED", "JPY"],
        exchange_rate_count
    ),
    "base_currency": "INR",
})

exchange_rates["exchange_rate"] = exchange_rates["currency"].map({
    "USD": 86.0,
    "EUR": 96.0,
    "GBP": 112.0,
    "AED": 23.4,
    "JPY": 0.58
})

exchange_rates["exchange_rate"] *= np.random.uniform(
    0.97, 1.03, exchange_rate_count
)

exchange_rates.to_csv(
    OUTPUT_DIR / "exchange_rates.csv", index=False
)

print("Exchange Rates dataset generated successfully!")
print("Total exchange rates:", len(exchange_rates))
# Generate Countries Dataset

countries_data = pd.DataFrame({
    "country_id": [
        f"CTY{i:03d}" for i in range(1, 21)
    ],
    "country_name": [
        "India", "USA", "Germany", "UK", "UAE",
        "Japan", "France", "China", "Canada", "Australia",
        "Singapore", "Italy", "Spain", "Brazil", "South Korea",
        "Netherlands", "Saudi Arabia", "Switzerland",
        "Malaysia", "Thailand"
    ],
    "currency": [
        "INR", "USD", "EUR", "GBP", "AED",
        "JPY", "EUR", "CNY", "CAD", "AUD",
        "SGD", "EUR", "EUR", "BRL", "KRW",
        "EUR", "SAR", "CHF", "MYR", "THB"
    ],
    "region": [
        "Asia", "North America", "Europe", "Europe", "Asia",
        "Asia", "Europe", "Asia", "North America", "Oceania",
        "Asia", "Europe", "Europe", "South America", "Asia",
        "Europe", "Asia", "Europe", "Asia", "Asia"
    ],
    "trade_status": [
        "Domestic", "International", "International",
        "International", "International", "International",
        "International", "International", "International",
        "International", "International", "International",
        "International", "International", "International",
        "International", "International", "International",
        "International", "International"
    ]
})

countries_data.to_csv(
    OUTPUT_DIR / "countries.csv", index=False
)

print("Countries dataset generated successfully!")
print("Total countries:", len(countries_data))