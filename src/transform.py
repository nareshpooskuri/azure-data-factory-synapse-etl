"""Local equivalent of the ADF/Synapse transform for testing."""
import csv
import os


def transform(rows):
    cleaned = {}
    for row in rows:
        if not row["customer_id"] or not row["amount"]:
            continue
        cleaned[row["order_id"]] = {
            "order_id": int(row["order_id"]),
            "customer_id": int(row["customer_id"]),
            "order_date": row["order_date"],
            "region": row["region"].title(),
            "amount": float(row["amount"]),
        }
    return sorted(cleaned.values(), key=lambda r: r["order_id"])


if __name__ == "__main__":
    with open("data/orders.csv", newline="") as fh:
        result = transform(list(csv.DictReader(fh)))
    os.makedirs("out", exist_ok=True)
    with open("out/orders_curated.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(result[0]))
        writer.writeheader()
        writer.writerows(result)
    print(f"Wrote {len(result)} curated orders")
