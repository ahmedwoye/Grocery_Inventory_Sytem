"""
Storage module for the Grocery Inventory Management System.
Loads and saves product and batch data using CSV files.
"""

import csv
from pathlib import Path

# Store data in a writable folder inside the project
BASE_FOLDER = Path(__file__).resolve().parent
DATA_FOLDER = BASE_FOLDER / "data"

DATA_FILE = DATA_FOLDER / "inventory.csv"
BATCH_FILE = DATA_FOLDER / "batches.csv"


def load_inventory():
    """Load grocery products from inventory.csv."""
    inventory = {}

    if not DATA_FILE.exists():
        return inventory

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            product_id = row["product_id"]

            inventory[product_id] = {
                "name": row["name"],
                "category": row["category"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"]),
                "reorder_level": int(row["reorder_level"])
            }

    return inventory

def save_inventory(inventory):
    """Save product data to inventory.csv."""
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "product_id",
        "name",
        "category",
        "price",
        "quantity",
        "reorder_level"
    ]

    try:
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for product_id, product in inventory.items():
                writer.writerow({
                    "product_id": product_id,
                    **product
                })

    except PermissionError as error:
        raise PermissionError(
            f"Cannot write to inventory file: {DATA_FILE}. "
            "Close the file if it is open in Excel and check folder permissions."
        ) from error


def save_batches(batches):
    """Save batch information to batches.csv."""
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "batch_id",
        "product_id",
        "quantity",
        "expiry_date"
    ]

    try:
        with BATCH_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for batch_id, batch in batches.items():
                writer.writerow({
                    "batch_id": batch_id,
                    **batch
                })

    except PermissionError as error:
        raise PermissionError(
            f"Cannot write to batches file: {BATCH_FILE}. "
            "Close the file if it is open in Excel and check folder permissions."
        ) from error
 
def load_batches():
    """Load batch information from batches.csv."""
    batches = {}

    if not BATCH_FILE.exists():
        return batches

    with BATCH_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            batch_id = row["batch_id"]

            batches[batch_id] = {
                "product_id": row["product_id"],
                "quantity": int(row["quantity"]),
                "expiry_date": row["expiry_date"]
            }

    return batches


 

def update_inventory_quantities(inventory, batches):
    """Update product quantities using the quantities in their batches."""
    for product_id, product in inventory.items():
        total_quantity = sum(
            batch["quantity"]
            for batch in batches.values()
            if batch["product_id"] == product_id
        )

        product["quantity"] = total_quantity

    return inventory
