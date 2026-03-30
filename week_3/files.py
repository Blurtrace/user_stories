# ============================================================
# files.py - CSV persistence module
# Handles saving and loading inventory data to/from CSV files
# ============================================================

import csv
import os

# Fixed CSV file path
CSV_PATH = "inventory.csv"


def save_csv(inventory, path=CSV_PATH, include_header=True):
    """
    Saves the inventory to a CSV file.

    Parameters:
        inventory (list): List of product dictionaries.
        path (str): File path to write the CSV (default: inventory.csv).
        include_header (bool): Whether to write the header row.

    Returns:
        None
    """
    # Do not save if inventory is empty
    if len(inventory) == 0:
        print("Inventory is empty. Nothing to save.")
        return

    try:
        # Open the file in write mode with UTF-8 encoding
        with open(path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Write header row if requested
            if include_header:
                writer.writerow(["name", "price", "quantity"])

            # Write each product as a row
            for product in inventory:
                writer.writerow([product["name"], product["price"], product["quantity"]])

        print(f"Inventory saved in: {path}")

    except PermissionError:
        print(f"Permission denied: cannot write to '{path}'. Check file permissions.")
    except OSError as e:
        print(f"Error saving file: {e}")


def load_csv(path=CSV_PATH):
    """
    Loads inventory data from a CSV file with full validation.

    Parameters:
        path (str): File path to read the CSV (default: inventory.csv).

    Returns:
        list or None: List of valid product dictionaries, or None if load fails.
    """
    loaded    = []
    error_count = 0

    try:
        # Check if file exists before opening
        if not os.path.exists(path):
            print(f"File '{path}' not found.")
            return None

        with open(path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            # Read and validate the header row
            header = next(reader, None)
            if header != ["name", "price", "quantity"]:
                print("Invalid CSV header. Expected: name,price,quantity")
                return None

            # Validate and parse each data row
            for line_number, row in enumerate(reader, start=2):

                # Each row must have exactly 3 columns
                if len(row) != 3:
                    error_count += 1
                    continue

                name, price_str, quantity_str = row

                try:
                    price    = float(price_str)
                    quantity = int(quantity_str)

                    # Price and quantity must be non-negative
                    if price < 0 or quantity < 0:
                        error_count += 1
                        continue

                    loaded.append({"name": name, "price": round(price, 2), "quantity": quantity})

                except ValueError:
                    # Row has non-numeric price or quantity
                    error_count += 1
                    continue

    except UnicodeDecodeError:
        print(f"Encoding error reading '{path}'. Make sure the file is UTF-8.")
        return None
    except Exception as e:
        print(f"Unexpected error loading file: {e}")
        return None

    # Report any invalid rows that were skipped
    if error_count > 0:
        print(f"{error_count} invalid row(s) skipped.")

    return loaded


def merge_inventories(current, incoming):
    """
    Merges an incoming product list into the current inventory.
    Policy: if name matches, sum quantities and update to the new price.
    If name is new, append it.

    Parameters:
        current (list): Existing inventory list (modified in place).
        incoming (list): New products loaded from CSV.

    Returns:
        dict: Summary with counts of updated and added products.
    """
    updated_count = 0
    added_count   = 0

    for new_product in incoming:
        # Search for a matching product in current inventory
        match = None
        for product in current:
            if product["name"].lower() == new_product["name"].lower():
                match = product
                break

        if match:
            # Product exists: sum quantity, update price
            match["quantity"] += new_product["quantity"]
            match["price"]     = new_product["price"]
            updated_count += 1
        else:
            # Product is new: append it
            current.append(new_product)
            added_count += 1

    return {"updated": updated_count, "added": added_count}