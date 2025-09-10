import math

# Ask user for input

num = float(input("Enter a number: "))

#Calculations using math module

square_root = math.sqrt(num)
natural_root = math.log(num)     #log base e
sine_value = math.sin(num)     # sine in radians

#Display results

print(f"Square root of {num} is : {square_root}")
print(f"Natural logarithm of {num} is: {natural_root}")
print(f"Sine of {num} (in radians) is : {sine_value})")
