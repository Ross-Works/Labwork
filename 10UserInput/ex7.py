# Ask user for two numbers and display their sum, difference, product and quotient.
first_num = float(input("Enter first number:"))
second_num = float(input("Enter second number:"))
add = first_num + second_num
diff = first_num - second_num
product =first_num*second_num
quotient = first_num/second_num
print(f"The sum of two numbers is {add}")
print(f"The diff of two numbers is {diff}")
print(f"The product of two numbers is {product}")
print(f"The quotient of two numbers is {quotient:.2f}")