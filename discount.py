"""  
This program calculates discounts for a retail store based on the customer's  
subtotal and the day of the week. If today is Tuesday or Wednesday and the  
subtotal is $50 or greater, a discount of 10% is applied. The program then  
computes the sales tax and total amount due.  
"""  

# Set the day of the week manually for testing (0=Monday, 1=Tuesday, ..., 6=Sunday)  
day_of_week = 2  # Set this as needed for testing (1 for Tuesday, 2 for Wednesday)  

# Initialize subtotal  
subtotal = 0.0  

# Loop to get price and quantity until the user enters "0" for the price  
while True:  
    price = float(input("Please enter the item price (or enter 0 to finish): "))  
    if price == 0:  
        break  
    quantity = int(input("Please enter the quantity: "))  
    subtotal += price * quantity  

# Constants  
TAX_RATE = 0.06  
DISCOUNT_RATE = 0.10  
DISCOUNT_THRESHOLD = 50.0  

# Check for discount eligibility  
discount_amount = 0.0  

if (day_of_week == 1 or day_of_week == 2) and subtotal >= DISCOUNT_THRESHOLD:  # Tuesday or Wednesday  
    discount_amount = subtotal * DISCOUNT_RATE  
    subtotal -= discount_amount  

# Calculate sales tax and total amount due  
sales_tax_amount = subtotal * TAX_RATE  
total_amount_due = subtotal + sales_tax_amount  

# Print results  
if discount_amount > 0:  
    print(f"Discount amount: ${discount_amount:.2f}")  

print(f"Sales tax amount: ${sales_tax_amount:.2f}")  
print(f"Total: ${total_amount_due:.2f}") 