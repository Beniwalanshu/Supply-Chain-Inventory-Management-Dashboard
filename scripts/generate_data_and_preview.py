import os
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(303)
random.seed(303)

os.makedirs("data", exist_ok=True)
os.makedirs("images", exist_ok=True)

n_rows = 2600

warehouses = [
    ("Bhiwandi Fulfillment Hub", "Mumbai", "West"),
    ("Farukhnagar Mega Warehouse", "Gurugram", "North"),
    ("Hoskote Logistics Park", "Bengaluru", "South"),
    ("Sriperumbudur Hub", "Chennai", "South"),
    ("Dankuni Freight Center", "Kolkata", "East"),
    ("Sanand Supply Hub", "Ahmedabad", "West"),
]

suppliers = [
    "Bharat Precision Components",
    "Deccan Packaging & Plastics",
    "NorthStar Electronics Mfg",
    "Kaveri Agro & FMCG Supply",
    "Aravalli Industrial Goods",
    "Vindhya Pharma & Care",
]

skus = {
    "Electronics & Components": [
        ("SKU-101", "Smart IoT Sensor Module", 1250, 2100, 120),
        ("SKU-102", "Lithium Battery Pack 10Ah", 1800, 2950, 90),
        ("SKU-103", "Industrial Router Gateway", 3200, 5200, 60),
    ],
    "FMCG & Packaged Goods": [
        ("SKU-201", "Organic Cold-Pressed Oil 5L", 680, 1050, 250),
        ("SKU-202", "Premium Assam Tea Carton", 420, 720, 300),
        ("SKU-203", "Protein Nutrition Jar 1kg", 890, 1490, 180),
    ],
    "Packaging & Industrial": [
        ("SKU-301", "Corrugated Heavy Box Bundle", 180, 320, 500),
        ("SKU-302", "Stretch Wrap Industrial Roll", 310, 540, 350),
    ],
    "Healthcare Supplies": [
        ("SKU-401", "Digital BP Monitor Kit", 950, 1650, 140),
        ("SKU-402", "N95 Sterile Mask Box (50)", 340, 620, 280),
    ],
}

carriers = ["BlueDart Express", "Delhivery Freight", "Rivigo Surface", "TCI Express", "SafeExpress"]
carrier_weights = [0.26, 0.28, 0.18, 0.16, 0.12]

start_date = pd.to_datetime("2025-01-01")
end_date = pd.to_datetime("2026-11-30")
days_span = (end_date - start_date).days

records = []
for i in range(1, n_rows + 1):
    shipment_id = f"SHP-{20260000 + i}"
    order_date = start_date + pd.Timedelta(days=random.randint(0, days_span))

    wh_name, city, region = random.choice(warehouses)
    supplier = random.choice(suppliers)
    carrier = random.choices(carriers, weights=carrier_weights, k=1)[0]

    cat = random.choices(
        list(skus.keys()),
        weights=[0.30, 0.34, 0.20, 0.16],
        k=1,
    )[0]
    sku_code, prod_name, unit_cost, sell_price, reorder_level = random.choice(skus[cat])

    units_sold = random.randint(15, 160)
    stock_on_hand = random.randint(10, int(reorder_level * 2.4))

    if stock_on_hand == 0:
        stock_status = "Out of Stock"
    elif stock_on_hand <= reorder_level:
        stock_status = "Low Stock (Reorder)"
    elif stock_on_hand > reorder_level * 1.9:
        stock_status = "Overstock"
    else:
        stock_status = "Optimal"

    expected_lead_days = random.randint(3, 6)
    delay_days = random.choices([0, 1, 2, 3, 4], weights=[0.66, 0.16, 0.10, 0.05, 0.03], k=1)[0]
    actual_lead_days = expected_lead_days + delay_days
    on_time_delivery = "Yes" if delay_days == 0 else "No"

    defect_rate_pct = round(random.uniform(0.2, 4.5), 2)
    inventory_value = round(stock_on_hand * unit_cost, 2)
    holding_cost = round(inventory_value * 0.025, 2)
    freight_cost = round(units_sold * random.uniform(18, 45) + (delay_days * 150), 2)
    revenue = round(units_sold * sell_price, 2)
    cogs = round(units_sold * unit_cost, 2)
    net_profit = round(revenue - cogs - freight_cost - holding_cost, 2)

    records.append([
        shipment_id,
        order_date.strftime("%Y-%m-%d"),
        wh_name,
        city,
        region,
        supplier,
        carrier,
        cat,
        sku_code,
        prod_name,
        unit_cost,
        sell_price,
        units_sold,
        stock_on_hand,
        reorder_level,
        stock_status,
        expected_lead_days,
        actual_lead_days,
        on_time_delivery,
        defect_rate_pct,
        inventory_value,
        holding_cost,
        freight_cost,
        revenue,
        net_profit,
    ])

columns = [
    "Shipment_ID", "Order_Date", "Warehouse_Name", "City", "Region",
    "Supplier_Name", "Logistics_Carrier", "Category", "SKU_Code", "Product_Name",
    "Unit_Cost_INR", "Selling_Price_INR", "Units_Sold",
    "Stock_On_Hand", "Reorder_Level", "Stock_Status",
    "Expected_Lead_Days", "Actual_Lead_Days", "On_Time_Delivery",
    "Defect_Rate_Pct", "Inventory_Value_INR", "Holding_Cost_INR",
    "Freight_Cost_INR", "Revenue_INR", "Net_Profit_INR"
]

df = pd.DataFrame(records, columns=columns)
df.to_csv("data/supply_chain_inventory_data.csv", index=False)
print(f"Saved data/supply_chain_inventory_data.csv ({len(df)} rows)")

# Generate dark-theme supply chain preview chart for README
fig, axes = plt.subplots(1, 2, figsize=(13, 5), dpi=150)
fig.patch.set_facecolor("#0B1120")

wh_inv = df.groupby("Warehouse_Name")["Inventory_Value_INR"].sum().sort_values() / 1e5
axes[0].barh(wh_inv.index, wh_inv.values, color="#8B5CF6", height=0.55)
axes[0].set_title("Inventory Valuation by Warehouse (₹ Lakhs)", color="white", fontsize=11, fontweight="bold", pad=12)
axes[0].set_facecolor("#111827")
axes[0].tick_params(colors="#CBD5E1")
for spine in axes[0].spines.values():
    spine.set_color("#1E293B")
for idx, val in enumerate(wh_inv.values):
    axes[0].text(val + 4, idx, f"₹{val:.1f}L", va="center", color="white", fontsize=9)

stock_counts = df["Stock_Status"].value_counts()
colors = ["#10B981", "#F59E0B", "#06B6D4", "#EF4444"]
axes[1].pie(
    stock_counts.values,
    labels=stock_counts.index,
    autopct="%1.1f%%",
    startangle=135,
    colors=colors,
    textprops={"color": "white", "fontsize": 9},
    wedgeprops={"width": 0.45, "edgecolor": "#0B1120"},
)
axes[1].set_title("Warehouse Stock Health Distribution", color="white", fontsize=11, fontweight="bold", pad=12)

plt.tight_layout()
plt.savefig("images/dashboard_preview.png", facecolor=fig.get_facecolor())
print("Saved images/dashboard_preview.png")