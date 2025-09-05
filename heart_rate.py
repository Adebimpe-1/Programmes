# This program calculates the heart rate range for strengthening the heart 
#based on the person's age. The maximum heart rate is determined by   
#subtracting the age from 220, and the target heart rate range is   
#between 65% and 85% of that maximum rate.  


# User input for age  
age = int(input("Please enter your age: "))  

# Calculation of maximum heart rate  
max_heart_rate = 220 - age  

# Calculate target heart rate range  
slowest_rate = int(max_heart_rate * 0.65)  
fastest_rate = int(max_heart_rate * 0.85)  

# Print the result  
print(f"When you exercise to strengthen your heart, you should keep your heart rate between {slowest_rate: .0f} and {fastest_rate: .0f} beats per minute.")  