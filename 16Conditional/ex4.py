# Ask user for two numbers and display the largest in format: The largest number is 5

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if num1 > num2:
    print(f"The largest number is {num1}")
elif num2 > num1:
    print(f"The largest number is {num2}")
else:
    print("Both numbers are equal.")
