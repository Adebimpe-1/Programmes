"""  
This program calculates the number of boxes necessary to pack manufactured items.  
The user will provide the total number of items and the number of items that can  
be packed in each box. The program will output the total number of boxes required.  
"""  

# Get user input for the total number of items  
num_items = int(input("Enter the number of items: "))  

# Get user input for the number of items per box  
items_per_box = int(input("Enter the number of items per box: "))  

# Calculate the number of boxes needed using integer arithmetic  
num_boxes = (num_items + items_per_box - 1) // items_per_box  # This rounds up  

# Print the result  
print(f"For {num_items} items, packing {items_per_box} items in each box, you will need {num_boxes} boxes.")  