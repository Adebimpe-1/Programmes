from datetime import datetime

TAX_RATE = 0.06
DISCOUNT_THRESHOLD = 50.0
DISCOUNT_RATE = 0.10

# input current day name (e.g., "Tuesday")
dow = datetime.now().weekday()  # 0 = Monday, 6 = Sunday
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
today = days[dow]
print("Today is", today)

# Build subtotal from a simple fixed sequence of items
subtotal = 0.0

# Example items (price, quantity). Replace with actual interactive input if needed.
items = [
    (12.99, 2),
    (5.50, 3),
    (9.99, 1)
]

# Compute subtotal from items
for price, quantity in items:
    subtotal += price * quantity

# Discount logic
discount_amount = 0.0
if subtotal >= DISCOUNT_THRESHOLD and today in ["Tuesday", "Wednesday"]:
    discount_amount = subtotal * DISCOUNT_RATE

discounted_subtotal = subtotal - discount_amount
tax_amount = discounted_subtotal * TAX_RATE
total_due = discounted_subtotal + tax_amount

# Print results
if discount_amount > 0:
    print(f"Discount applied: -${discount_amount:.2f}")
else:
    print("No discount applied.")

print(f"Sales tax (6%): ${tax_amount:.2f}")
print(f"Total amount due: ${total_due:.2f}")

# Enhancement: amount needed for discount if today is Tue/Wed and subtotal below threshold
if today in ["Tuesday", "Wednesday"] and subtotal < DISCOUNT_THRESHOLD:
    needed = max(0.0, DISCOUNT_THRESHOLD - subtotal)
    print(f"To receive the discount today, add ${needed:.2f} more in purchases.")