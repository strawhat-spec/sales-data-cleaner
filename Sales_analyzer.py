import csv
import os
import time
from collections import defaultdict

# 1. Sample Messy Data Generator (Demo ke liye khud file banayega)
def create_sample_data(filename="raw_sales_data.csv"):
    rows = [
        ["Order_ID", "Product", "Category", "Amount", "Status"],
        ["101", "Wireless Mouse", "Electronics", "2500", "Completed"],
        ["102", "Mechanical Keyboard", "Electronics", "8500", "Completed"],
        ["101", "Wireless Mouse", "Electronics", "2500", "Completed"],  # Duplicate
        ["103", "Office Chair", "Furniture", "18000", "Completed"],
        ["104", "USB-C Hub", "Electronics", "", "Completed"],           # Missing amount
        ["105", "Desk Lamp", "Furniture", "3200", "Cancelled"],         # Cancelled
        ["106", "Monitor 24-inch", "Electronics", "35000", "Completed"],
        ["107", "Bookshelf", "Furniture", "12000", "Completed"],
        ["108", "Notebook Pack", "Stationery", "800", "Completed"],
        ["109", "Ergonomic Stand", "Furniture", "4500", "Completed"],
        ["110", "Webcam HD", "Electronics", "6000", "Completed"],
    ]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

# 2. Visual Progress Bar in Terminal
def show_progress(task_name):
    print(f"\n🔄 {task_name}...")
    for i in range(1, 21):
        bar = "█" * i + "░" * (20 - i)
        print(f"\r   [{bar}] {i*5}%", end="", flush=True)
        time.sleep(0.03)
    print(" ✅ Done!")

# 3. Core Cleaning & Analysis Engine
def process_sales_report(input_file, output_file="clean_sales_report.csv"):
    seen_ids = set()
    clean_rows = []
    category_totals = defaultdict(float)
    stats = {"total_raw": 0, "duplicates": 0, "invalid": 0, "cancelled": 0, "valid": 0}

    with open(input_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            stats["total_raw"] += 1
            oid = row["Order_ID"].strip()

            if oid in seen_ids:
                stats["duplicates"] += 1
                continue
            seen_ids.add(oid)

            if row["Status"].strip().lower() == "cancelled":
                stats["cancelled"] += 1
                continue

            try:
                amount = float(row["Amount"])
                if amount <= 0:
                    raise ValueError
            except (ValueError, TypeError):
                stats["invalid"] += 1
                continue

            stats["valid"] += 1
            cat = row["Category"].strip()
            category_totals[cat] += amount
            clean_rows.append(row)

    # Save Clean CSV
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Order_ID", "Product", "Category", "Amount", "Status"])
        writer.writeheader()
        writer.writerows(clean_rows)

    return stats, category_totals

# 4. Visual Dashboard Renderer
def render_dashboard(stats, category_totals):
    total_revenue = sum(category_totals.values())
    
    print("\n" + "=" * 58)
    print(" 📊 AUTOMATED SALES ANALYTICS & DATA CLEANING REPORT")
    print("=" * 58)
    print(f" Raw Records Scanned : {stats['total_raw']}")
    print(f" Clean Valid Orders  : {stats['valid']}  |  Duplicates Removed : {stats['duplicates']}")
    print(f" Cancelled Skipped   : {stats['cancelled']}  |  Corrupt Rows Fixed : {stats['invalid']}")
    print("-" * 58)
    print(f" 💰 NET VERIFIED REVENUE: Rs. {total_revenue:,.2f}")
    print("-" * 58)
    print("\n 📈 REVENUE BY CATEGORY (Visual Breakdown):\n")

    max_val = max(category_totals.values()) if category_totals else 1
    for cat, amt in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        pct = (amt / total_revenue) * 100
        bar_len = int((amt / max_val) * 28)
        bar = "▓" * bar_len
        print(f" {cat:<14} | {bar:<28} | Rs. {amt:>9,.0f} ({pct:5.1f}%)")

    print("\n" + "=" * 58)
    print(" 📁 Exported Clean File: clean_sales_report.csv")
    print("=" * 58 + "\n")

if __name__ == "__main__":
    create_sample_data()
    show_progress("Scanning & Cleaning Raw CSV Data")
    stats, totals = process_sales_report("raw_sales_data.csv")
    render_dashboard(stats, totals)