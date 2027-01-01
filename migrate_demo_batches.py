import csv
from pathlib import Path
from datetime import date, timedelta

DATA_FOLDER = Path(__file__).parent / "data"
INVENTORY_FILE = DATA_FOLDER / "inventory.csv"
BATCHES_FILE = DATA_FOLDER / "batches.csv"


def create_demo_batches():
    batches = []

    with open(INVENTORY_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for index, product in enumerate(reader, start=1):
            quantity = int(product["quantity"])

            # Products with zero stock do not need a batch.
            if quantity <= 0:
                continue

            # Demonstration date only, not a real product expiry date.
            expiry_date = date.today() + timedelta(days=30 + index % 31)

            batches.append({
                "batch_id": f"B{index:03d}",
                "product_id": product["product_id"],
                "quantity": quantity,
                "expiry_date": expiry_date.isoformat()
            })

    with open(BATCHES_FILE, "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "batch_id",
            "product_id",
            "quantity",
            "expiry_date"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(batches)

    print(f"Created {len(batches)} demonstration batches.")
    print(f"Saved to: {BATCHES_FILE}")


if __name__ == "__main__":
    create_demo_batches()
