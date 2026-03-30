# Function to validate that the user enters a number (int or float)
# message: text shown to the user | input_type: "float" by default or "int"
def get_numeric_input(message, input_type="float"):

    # Flag variable to control the loop, starts as False to keep it running
    number_validator = False

    # Loop runs while number_validator is False (invalid input)
    while number_validator == False:

        # Ask the user for input and remove extra spaces
        value = input(message).strip()

        try:
            # Try to convert the input to a float
            number = float(value)

            # Validate that the number is positive
            if number <= 0:
                print("Enter a positive number")
                continue

            # If int is expected, validate it has no decimals
            if input_type == "int":
                if not number.is_integer():
                    print("Enter a whole number")
                    continue
                # Convert to int if valid
                number = int(number)
            else:
                # Round to 2 decimals for float
                number = round(number, 2)

            # If everything is valid, stop the loop
            number_validator = True

        except ValueError:
            # If the input is not a number, show an error and repeat
            print("Enter only numbers")

    # Return the validated number outside the loop
    return number


# Ask the user for their name
name = input("Enter your name: ")

# Show a welcome message with the user's name
print("Welcome to Riwi's inventory", name)

# Ask the user for the product name
product = input("Enter the product: ")

# Ask for the price using the validation function (float by default)
price = get_numeric_input("Price: ")

# Ask for the amount using the validation function (int expected)
amount = get_numeric_input("Amount: ", "int")

# Calculate the total price by multiplying price and amount
total_price = price * amount

# Show the final summary with all product information
print(f'Product: {product} | Price: {price:.2f} | Amount: {amount} | Total price: {total_price}$COP')

# -------------------------------------------------------
# PROGRAM SUMMARY:
# This program registers a product in an inventory system.
# It asks the user for their name, the product name, price and amount.
# It validates that price and amount are positive numeric values,
# ensuring price is a float and amount is a whole number.
# Finally, it calculates and displays the total price in COP.
# -------------------------------------------------------