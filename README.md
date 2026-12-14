# 🚚 Supply Chain & Inventory Management Dashboard (Power BI)

An end-to-end **Power BI Supply Chain & Warehouse Analytics solution** monitoring inventory valuation, reorder alerts, overstock risk, On-Time Delivery (OTD %), supplier lead times, defect rates, and freight cost efficiency across 2,600 shipments and 6 Indian fulfillment hubs.

![Dashboard Preview](images/dashboard_preview.png)

---

## 🎯 Business & Operations Objectives
1. **Inventory Health & Stock Optimization:** Track Total Inventory Valuation (₹ Lakhs), Stock-on-Hand, Low-Stock Reorder Alerts, and Overstock carrying costs across warehouses.
2. **Logistics & Carrier Benchmarking:** Measure On-Time Delivery (OTD %) and Actual vs. Expected Lead Times across carriers (`BlueDart Express`, `Delhivery Freight`, `Rivigo Surface`, `TCI Express`, `SafeExpress`).
3. **Supplier Quality Control:** Evaluate vendor defect rates (%) and lead-time reliability across 6 key suppliers.
4. **Logistics Cost & Profitability:** Monitor Freight Cost % of Revenue, Warehouse Holding Costs, and Net Supply Chain Profit.

---

## 📊 Key KPIs & DAX Measures Implemented
- **Total Inventory Value (₹):** Current capital locked in warehouse stock (`Stock_On_Hand * Unit_Cost_INR`).
- **On-Time Delivery (OTD %):** Percentage of shipments delivered within expected SLA lead days.
- **Low Stock & Overstock Alerts:** Automated SKU threshold classification against `Reorder_Level`.
- **Avg Lead Time (Days) & Defect Rate %:** Supplier fulfillment speed and quality scorecards.
- **Freight Cost % of Revenue:** `DIVIDE([Total Freight Cost], [Total Supply Chain Revenue], 0)`

---

## 🔍 Key Insights Discovered
- **Warehouse Capital Concentration:** **Bhiwandi (Mumbai)**, **Farukhnagar (Gurugram)**, and **Hoskote (Bengaluru)** hold the largest share of high-value electronics and healthcare inventory.
- **Stock Risk Balance:** Roughly **20–25% of SKU batches** fall into `Low Stock (Reorder)` thresholds, requiring automated replenishment triggers to prevent stockouts.
- **Delivery SLA Performance:** Overall On-Time Delivery averages **~66%**, with delayed shipments incurring additional freight penalties and compressing net margins.

---

## 🛠️ Tools & Tech Stack
- **BI & Visualization:** Microsoft Power BI Desktop, DAX, Power Query
- **Data Engineering & Preview:** Python (`pandas`, `numpy`, `matplotlib`)
- **Dataset:** 2,600 structured Indian supply chain records (`data/supply_chain_inventory_data.csv`)

---

## 📂 Repository Structure
- `data/supply_chain_inventory_data.csv` — Warehouse, supplier & shipment dataset
- `dax/dax_measures.dax` — Custom DAX measures for OTD%, Inventory Valuation, and Freight %
- `scripts/generate_data_and_preview.py` — Reproducible data & chart generator
- `images/dashboard_preview.png` — Visual preview of warehouse valuation & stock health

---

## 👤 Author
**Ashwarya Kumar**  
Aspiring Data Analyst | Python • SQL • Power BI • Excel  
[GitHub Profile](https://github.com/Beniwalanshu)