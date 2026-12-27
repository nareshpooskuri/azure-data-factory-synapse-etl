import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from transform import transform


def test_transform_dedupes_and_drops_nulls():
    rows = [
        {"order_id": "1", "customer_id": "101", "order_date": "2026-01-01", "region": "west", "amount": "10"},
        {"order_id": "1", "customer_id": "101", "order_date": "2026-01-01", "region": "west", "amount": "10"},
        {"order_id": "2", "customer_id": "", "order_date": "2026-01-01", "region": "east", "amount": "5"},
    ]
    result = transform(rows)
    assert len(result) == 1
    assert result[0]["region"] == "West"
