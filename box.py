import math

# User prompt for input
total_items = int(input("Enter the number of items: ").strip())
items_per_box = int(input("Enter the number of items per box: ").strip())

# Validate inputs for non-negative items
if total_items < 0 or items_per_box <= 0:
    print("Error: Please enter non-negative total items and positive items per box.")
    import sys
    sys.exit(1)

# Compute boxes using ceiling division
boxes_needed = math.ceil(total_items / items_per_box) if total_items > 0 else 0

# Output
print(f"For {total_items} items, packing {items_per_box} items in each box, you will need {boxes_needed} boxes.")