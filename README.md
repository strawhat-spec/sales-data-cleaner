# Automated Sales Analytics & Data Cleaning Tool

A fast, zero-dependency Python automation script designed to clean messy CSV sales records, remove duplicate transactions, filter invalid or cancelled entries, and generate a visual terminal analytics report alongside a clean exported CSV file.

## Key Features
- **Automated Data Cleaning:** Detects and removes duplicate Order_IDs, filters out cancelled orders, and handles corrupt or missing financial entries safely.
- **Visual Terminal Dashboard:** Generates an ASCII bar chart showing revenue distribution across product categories.
- **Clean CSV Export:** Outputs a verified, ready-to-use `clean_sales_report.csv` file for Excel or BI tools.
- **Zero External Dependencies:** Built using Python's standard library (`csv`, `collections`, `time`).

## How to Run
Run `python3 sales_analyzer.py` in your terminal.
