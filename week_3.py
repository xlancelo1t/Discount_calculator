# Define a function that calculates the final price after discount (if applicable)
def calculate_discount(price, discount_percent):
    # Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = (discount_percent / 100) * price
        # Subtract the discount from the original price to get the final price
        final_price = price - discount_amount
        # Return the discounted price
        return final_price
    else:
        # If discount is less than 20%, return the original price unchanged
        return price

# Prompt the user to enter the original price and convert the input to a float
price = float(input("Enter the original price: "))

# Prompt the user to enter the discount percentage and convert the input to a float
discount_percent = float(input("Enter the discount percentage: "))

# Call the function to get the final price (either discounted or original)
final_price = calculate_discount(price, discount_percent)

# If discount is 20% or more, inform the user that a discount was applied
if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount: {final_price}")
# Otherwise, inform the user no discount was applied and show the original price
else:
    print(f"No discount applied. Original price: {final_price}")
