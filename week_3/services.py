# ============================================================
# services.py - Inventory business logic module
# Contains all CRUD operations and statistics for the inventory
# ============================================================


def add_product(inventory, name, price, quantity):
    """
    Adds a new product to the inventory.

    Parameters:
        inventory (list): List of product dictionaries.
        name (str): Product name.
        price (float): Product price (must be positive).
        quantity (int): Product quantity (must be positive).

    Returns:
        str: Success or error message.
    """
    # Check if the product already exists (case-insensitive)
    for product in inventory:
        if product["name"].lower() == name.lower():
            return f"Product '{name}' already exists. Use update to modify it."

    # Build the product dictionary and append it to the inventory
    product = {"name": name, "price": round(price, 2), "quantity": quantity}
    inventory.append(product)
    return f"Product '{name}' added successfully."


def show_inventory(inventory):
    """
    Displays all products in the inventory with formatted output.

    Parameters:
        inventory (list): List of product dictionaries.

    Returns:
        None
    """
    # Check if inventory is empty before printing
    if len(inventory) == 0:
        print("Inventory is empty.")
        return

    print("\n--- Inventory ---")
    print(f"{'#':<4} {'Name':<20} {'Price':>10} {'Quantity':>10} {'Subtotal':>12}")
    print("-" * 58)

    # Calculate and print subtotal for each product using a lambda
    subtotal = lambda p: p["price"] * p["quantity"]

    for i, product in enumerate(inventory, 1):
        print(
            f"{i:<4} {product['name']:<20} "
            f"${product['price']:>9.2f} "
            f"{product['quantity']:>10} "
            f"${subtotal(product):>11.2f}"
        )

    print("-" * 58)


def search_product(inventory, name):
    """
    Searches for a product by name in the inventory.

    Parameters:
        inventory (list): List of product dictionaries.
        name (str): Name of the product to search for.

    Returns:
        dict or None: The product dictionary if found, otherwise None.
    """
    # Iterate and compare names case-insensitively
    for product in inventory:
        if product["name"].lower() == name.lower():
            return product
    return None


def update_product(inventory, name, new_price=None, new_quantity=None):
    """
    Updates the price and/or quantity of an existing product.

    Parameters:
        inventory (list): List of product dictionaries.
        name (str): Name of the product to update.
        new_price (float, optional): New price to set.
        new_quantity (int, optional): New quantity to set.

    Returns:
        str: Success or error message.
    """
    # Search for the product first
    product = search_product(inventory, name)

    if product is None:
        return f"Product '{name}' not found."

    # Update only the fields that were provided
    if new_price is not None:
        product["price"] = round(new_price, 2)

    if new_quantity is not None:
        product["quantity"] = new_quantity

    return f"Product '{name}' updated successfully."


def delete_product(inventory, name):
    """
    Removes a product from the inventory by name.

    Parameters:
        inventory (list): List of product dictionaries.
        name (str): Name of the product to delete.

    Returns:
        str: Success or error message.
    """
    # Search for the product before attempting removal
    product = search_product(inventory, name)

    if product is None:
        return f"Product '{name}' not found."

    inventory.remove(product)
    return f"Product '{name}' deleted successfully."


def calculate_statistics(inventory):
    """
    Calculates key statistics from the inventory.

    Parameters:
        inventory (list): List of product dictionaries.

    Returns:
        dict: Dictionary with total_units, total_value,
              most_expensive, and highest_stock product info.
              Returns None if inventory is empty.
    """
    # Cannot calculate stats on an empty inventory
    if len(inventory) == 0:
        return None

    # Lambda to calculate subtotal per product
    subtotal = lambda p: p["price"] * p["quantity"]

    # Calculate total units and total value
    total_units = sum(p["quantity"] for p in inventory)
    total_value = sum(subtotal(p) for p in inventory)

    # Find the most expensive and highest stock products
    most_expensive   = max(inventory, key=lambda p: p["price"])
    highest_stock    = max(inventory, key=lambda p: p["quantity"])

    return {
        "total_units"    : total_units,
        "total_value"    : total_value,
        "most_expensive" : most_expensive,
        "highest_stock"  : highest_stock,
    }