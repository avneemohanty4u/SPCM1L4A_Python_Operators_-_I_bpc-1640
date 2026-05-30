import math

try:
    # 1. Take a number as input from the user and convert it to a float
    user_input = input("Enter a number to find its square root: ")
    number = float(user_input)
    
    # 2. Check if the number is negative (math.sqrt cannot handle negative real numbers)
    if number < 0:
        print("Error: Cannot calculate the real square root of a negative number.")
    else:
        # 3. Calculate and print the square root
        result = math.sqrt(number)
        print(f"The square root of {number} is {result}")

except ValueError:
    print("Invalid input! Please enter a valid numerical value.")
