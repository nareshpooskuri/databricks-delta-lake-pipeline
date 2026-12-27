# Databricks Delta Lake Medallion Pipeline

> Portfolio project by Naresh Pooskuri, Data Engineer. Built with sample data to demonstrate production-style data engineering patterns.

## Problem

Raw sales extracts arrive with duplicate orders and null customer/amount fields, which break downstream revenue reporting.

## Solution

A medallion pipeline lands raw data in Bronze, cleans and deduplicates it in Silver (Delta Lake `MERGE INTO` on Databricks), and publishes daily revenue by region in Gold for BI consumption.

## Architecture

```mermaid
flowchart LR
    A[CSV] --> B[Bronze Delta]
    B --> C[Silver Delta - clean/dedup]
    C --> D[Gold Delta - daily revenue]
    D --> E[Power BI]
```

## Tech Stack

Python, PySpark, Delta Lake, Databricks, SQL

## How to Run

```bash
pip install -r requirements.txt
python src/pipeline.py --input data/sales.csv --out out
pytest
```

## Sample Output

```text
order_date region orders revenue
2026-01-01 East        1   75.00
2026-01-01 West        1  120.50
2026-01-02 Central     1  210.25
2026-01-03 East        1   99.99
```

## Author

Naresh Pooskuri — Data Engineer

- GitHub: https://github.com/nareshpooskuri
- LinkedIn: https://linkedin.com/in/naresh-pooskuri-202357200
