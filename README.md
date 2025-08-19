# Price Discount Calculator

This Python script calculates the final price of an item after applying a discount, but only if the discount percentage is 20% or higher. If the discount is less than 20%, the original price remains unchanged.

***

## Features

- Accepts user input for the original price and discount percentage.
- Applies discount only if it is 20% or more.
- Calculates and displays the final price after discount.
- Displays a message indicating whether a discount was applied or not.

***

## How It Works

1. The script prompts the user to enter the original price.
2. The script then prompts the user to enter the discount percentage.
3. The function `calculate_discount(price, discount_percent)` checks if the discount is 20% or higher.
   - If yes, it calculates the discounted price and returns it.
   - Otherwise, it returns the original price unchanged.
4. The script prints the final price and a message indicating whether a discount was applied.

***

## Usage

1. Run the script in a Python environment.
2. When prompted, input the original price (a number, e.g., 100.0).
3. Input the discount percentage (a number, e.g., 25).
4. View the final price and the corresponding message output.

***

## Example

```
Enter the original price: 100
Enter the discount percentage: 30
Final price after 30.0% discount: 70.0
```

```
Enter the original price: 100
Enter the discount percentage: 10
No discount applied. Original price: 100.0
```

***

## Code Snippet

```python
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price

price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount: {final_price}")
else:
    print(f"No discount applied. Original price: {final_price}")
```

***

## Requirements

- Python 3.x

***

Feel free to modify the discount threshold or expand the script for additional functionality!
