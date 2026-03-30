def get_numeric_input(message, input_type = "float"):
    number_validator = False
    
    while number_validator == False:
        value = input(message).strip()

        try: 
            number = float(value)
            
            if number <= 0:
                print("Enter a positive number")
                continue
            
            if input_type == "init":
                if not number.is_integer():
                    print("Enter a whole number")
                    continue
                number = int(number)    
            else: 
                number = round(number, 2)
            
            number_validator = True
            
        except ValueError:
            print("Enter only numbers")

    return number
        
def get_yes_no(answer):
    answer_validator = False
    while answer_validator == False:
        value = input(answer).strip()
        
        if value == "y" or value == "n":
            answer_validator = True
        else:
            print("Enter only 'y' or 'n")
    
    return value

def show_menu():
    print("\n--- Inventory Menu ---")
    print("1. Register product")
    print("2. View inventory")
    print("3. Calculate total")
    print("4. Exit")
    

def get_menu_option():
    option_validator = False
    
    while option_validator == False:
        
        value = input("Select an option: ").strip()
        
        try: 
            
            option = int(value)
            
            if option < 1 or option > 4:
                print("Enter a valid option")
                continue
            
            option_validator = True
            
        except ValueError:
            print("Enter ony number")
    
    return option

def register_product(inventory):
    adding  = False
    while adding == False:
        print("\n--- Register Product ---")

        product_name = input("Product name: ")
        price        = get_numeric_input("Price: ")
        quantify       = get_numeric_input("Amount: ", "int")

        product = {"name": product_name, "price": price, "quantify": quantify}
        inventory.append(product)
        
        print(f"Product {product_name} registered successfully")
        answer = get_yes_no("Addd another product? (y/n): ")
        
        if answer == "n":
            adding = True
    
def view_inventory(inventory):
    print("\n--- View inventory")
    
    if len(inventory) == 0:
        print("No products registered yet")
        return
    
    for i, product in enumerate(inventory, 1):
        print("Showing inventory") 
        print(f"{i}. {product['name']} | Price: {product['price']:.2f} | Quantify: {product['quantify']}")

def calculate_total(invetory):
    print("\n--- Calculate total")
    
    if len(invetory) == 0:
        print("No products registered yet")
        return
    
    total = 0
    for product in invetory:
        total += product["price"] * product["quantify"]

    print("Calculating total")
    print(f"Total inventory value: {total:.2f}$COP")
    

inventory = []
running   = True

while running == True:
    
    show_menu()
    
    option = get_menu_option()
    
    if option == 1:
        register_product(inventory)
    
    elif option == 2:
        view_inventory(inventory)
    
    elif option == 3:
        calculate_total(inventory)
    
    elif option == 4:
        print("Goodbye!")
        running = False

        