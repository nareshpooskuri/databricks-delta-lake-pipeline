import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from pipeline import clean, gold


def test_clean_dedupes_and_drops_nulls():
    df = pd.DataFrame([
        {"order_id": 1, "customer_id": 10, "order_date": "2026-01-01", "region": "West", "amount": 10},
        {"order_id": 1, "customer_id": 10, "order_date": "2026-01-01", "region": "West", "amount": 10},
        {"order_id": 2, "customer_id": None, "order_date": "2026-01-01", "region": "East", "amount": 5},
    ])
    assert len(clean(df)) == 1


def test_gold_aggregates_revenue():
    df = clean(pd.DataFrame([
        {"order_id": 1, "customer_id": 10, "order_date": "2026-01-01", "region": "West", "amount": 10},
        {"order_id": 2, "customer_id": 11, "order_date": "2026-01-01", "region": "West", "amount": 15},
    ]))
    result = gold(df)
    assert result.iloc[0]["revenue"] == 25
