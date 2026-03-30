# ============================================================
# app.py - Main application entry point
# Inventory Manager: handles menu, input validation, and flow
# ============================================================

from week_3.services import(
    add_products,
    show_inventory,
    search_product,
    update_product,
    delete_product,
    calculate_stadistics,
)

from week_3.files import save_csv, load_csv, merge_inventories, csv_PATH

def get_numeric_input(message, input_type = "float"):
    """
    Prompts the user until a valid positive number is entered.
 
    Parameters:
        message (str): Prompt shown to the user.
        input_type (str): 'float' or 'int'.
 
    Returns:
        float or int: Validated positive number.
    """
    
    number_validator = False 
    
    while number_validator == False:
        value = input(message).strip()
        
        try:
            number = float(value)
            
            if number < 0:
                print("Enter a non-negative number")
                continue
            
            if input_type == "int":
                if not number.is_integer():
                    print("Enter a whole number")
                    continue
                number = int(number)
            else:
                number = round(number, 2)
            
            number_validator  = True
        
        except ValueError:
            print("Enter only numbers")
            
    return number

def get_menu_option(min_option, max_option):
    """
    Prompts the user until a valid menu option is entered.
 
    Parameters:
        min_option (int): Minimum valid option number.
        max_option (int): Maximum valid option number.
 
    Returns:
        int: Validated menu option.
    """
    
    option_validator = False
    
    while option_validator == False:
        value = input("Select an option: ").strip
        
        try:
            option = int(value)
            
            if option < min_option or option > max_option:
                print(f"Enter a valid option ({min_option} - {max_option})")
                continue
            
            option_validator = True
            
        except ValueError:
            print("Enter only numbers")
            
    return option

def get_yes_no(message):
    """
    Prompts the user until 'y' or 'n' is entered.
 
    Parameters:
        message (str): Prompt shown to the user.
 
    Returns:
        str: 'y' or 'n'.
    """
    
    answer_validator = False
    
    while answer_validator == False:
        value = input(message).strip().lower()
        
        if value == "y" or value == "n":
            answer_validator = True
        else: 
            print("Enter only 'y' or 'n'")

    return value

def show_menu():
    """Prints the main menu options."""
    print("\n========== Inventory Manager ==========")
    print("1. Add product")
    print("2. Show inventory")
    print("3. Search product")
    print("4. Update product")
    print("5. Delete product")
    print("6. Statistics")
    print("7. Save CSV")
    print("8. Load CSV")
    print("9. Exit")
    print("=======================================")
 
def handle_add(inventory):
    """Handles adding one or more products to the inventory."""
    adding = True
 
    while adding == True:
        print("\n--- Add Product ---")
        name     = input("Product name: ").strip()
        price    = get_numeric_input("Price: ")
        quantity = get_numeric_input("Quantity: ", "int")
 
        # Call service function and show result
        message = add_product(inventory, name, price, quantity)
        print(message)
 
        # Ask if the user wants to add another product
        answer = get_yes_no("Add another product? (y/n): ")
        if answer == "n":
            adding = False
 
 
def handle_show(inventory):
    """Handles displaying all products in the inventory."""
    show_inventory(inventory)
 
 
def handle_search(inventory):
    """Handles searching for a product by name."""
    print("\n--- Search Product ---")
    name    = input("Enter product name: ").strip()
    product = search_product(inventory, name)
 
    if product:
        print(f"\nProduct found:")
        print(f"  Name     : {product['name']}")
        print(f"  Price    : ${product['price']:.2f}")
        print(f"  Quantity : {product['quantity']}")
    else:
        print(f"Product '{name}' not found.")
 
 
def handle_update(inventory):
    """Handles updating the price and/or quantity of a product."""
    print("\n--- Update Product ---")
    name = input("Enter product name to update: ").strip()
 
    # Verify the product exists before asking for new values
    product = search_product(inventory, name)
    if not product:
        print(f"Product '{name}' not found.")
        return
 
    print(f"Current price: ${product['price']:.2f} | Current quantity: {product['quantity']}")
 
    # Ask which fields to update
    update_price    = get_yes_no("Update price? (y/n): ")
    new_price       = get_numeric_input("New price: ") if update_price == "y" else None
 
    update_quantity = get_yes_no("Update quantity? (y/n): ")
    new_quantity    = get_numeric_input("New quantity: ", "int") if update_quantity == "y" else None
 
    # Call service and show result
    message = update_product(inventory, name, new_price, new_quantity)
    print(message)
 
 
def handle_delete(inventory):
    """Handles deleting a product from the inventory."""
    print("\n--- Delete Product ---")
    name = input("Enter product name to delete: ").strip()
 
    # Confirm before deleting
    confirm = get_yes_no(f"Are you sure you want to delete '{name}'? (y/n): ")
    if confirm == "y":
        message = delete_product(inventory, name)
        print(message)
    else:
        print("Deletion cancelled.")
 
 
def handle_statistics(inventory):
    """Handles displaying inventory statistics."""
    print("\n--- Inventory Statistics ---")
    stats = calculate_statistics(inventory)
 
    if stats is None:
        print("Inventory is empty. No statistics available.")
        return
 
    print(f"  Total units    : {stats['total_units']}")
    print(f"  Total value    : ${stats['total_value']:.2f} COP")
    print(f"  Most expensive : {stats['most_expensive']['name']} (${stats['most_expensive']['price']:.2f})")
    print(f"  Highest stock  : {stats['highest_stock']['name']} ({stats['highest_stock']['quantity']} units)")
 
 
def handle_save(inventory):
    """Handles saving the inventory to a CSV file."""
    print("\n--- Save CSV ---")
    save_csv(inventory, CSV_PATH)
 
 
def handle_load(inventory):
    """Handles loading inventory data from a CSV file."""
    print("\n--- Load CSV ---")
    loaded = load_csv(CSV_PATH)
 
    if loaded is None:
        return
 
    products_loaded = len(loaded)
 
    # Ask the user whether to overwrite or merge
    print(f"\n{products_loaded} product(s) found in '{CSV_PATH}'.")
    print("Policy if merging: quantity is summed, price is updated to the new value.")
    action = get_yes_no("Overwrite current inventory? (y/n) [n = merge]: ")
 
    if action == "y":
        # Replace entire inventory with loaded data
        inventory.clear()
        inventory.extend(loaded)
        print(f"\nInventory replaced. {products_loaded} product(s) loaded.")
    else:
        # Merge loaded products into existing inventory
        summary = merge_inventories(inventory, loaded)
        print(f"\nMerge complete: {summary['added']} added, {summary['updated']} updated.")
 
 
# ── Main program ─────────────────────────────────────────────
 
# Initialize the inventory list
inventory = []
 
# Main loop runs until the user selects Exit
running = True
 
while running == True:
    show_menu()
    option = get_menu_option(1, 9)
 
    try:
        if option == 1:
            handle_add(inventory)
 
        elif option == 2:
            handle_show(inventory)
 
        elif option == 3:
            handle_search(inventory)
 
        elif option == 4:
            handle_update(inventory)
 
        elif option == 5:
            handle_delete(inventory)
 
        elif option == 6:
            handle_statistics(inventory)
 
        elif option == 7:
            handle_save(inventory)
 
        elif option == 8:
            handle_load(inventory)
 
        elif option == 9:
            print("Goodbye!")
            running = False
 
    except Exception as e:
        # Catch any unexpected error to keep the program running
        print(f"Unexpected error: {e}. Returning to menu.")
 
# ============================================================
# PROGRAM SUMMARY:
# This inventory manager lets users add, view, search, update,
# and delete products stored as dictionaries in a list.
# Statistics show total units, total value, most expensive
# and highest stock products. The inventory can be saved to
# and loaded from a CSV file (inventory.csv), with options
# to overwrite or merge on load. All input is validated and
# errors are handled without closing the program.
# Modules: app.py (main), services.py (logic), files.py (CSV)
# ============================================================