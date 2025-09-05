# Additional greetings, questions and exclamation are added at the end for creativity
import math  
from datetime import datetime  

# Get input from the user  
width = float(input("Enter the width of the tire in mm (ex 205): "))  
aspect_ratio = float(input("Enter the aspect ratio of the tire (ex 60): "))  
diameter = float(input("Enter the diameter of the wheel in inches (ex 15): "))  

# Calculate the volume using the formula  
volume = (math.pi * width ** 2 * aspect_ratio * (width *aspect_ratio + 2540 * diameter)) / 10_000_000_000  

# Output the result to the console  
print(f"The approximate volume is {volume:.2f} liters")  

# Get the current date in the specified format  
current_date = datetime.now().strftime("%Y-%m-%d")  

# Open volumes.txt for appending text  
with open("volumes.txt", "a") as file:  
    # Write the current date and tire specifications
 file.write(f"{current_date}, {width}, {aspect_ratio}, {diameter}, {volume:.2f}\n")

# Additional greetings, questions and exclamation added for creativity
print("Tire specifications have been saved to volumes.txt.")  

def ask_yes_no(question):
    while True:
        response = input(question + " (yes/no): ").strip().lower()
        if response in ["yes", "y" , "yeah" , "ya", "yas"]:
            return True
        elif response in ["no", "n", "nope", "na"]:
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

# Ask if the user wants to buy tires
if ask_yes_no("Do you want to buy tires with these dimensions?"):
    phone_number = input("Please enter your phone number: ").strip()
    # Append the phone number to the file
    with open("volumes.txt", "a") as file:
        file.write(f"Phone Number: {phone_number}\n")
    print("Thank you! Your phone number has been saved.")
else:
    print("No problem. Thank you for your time!!")
