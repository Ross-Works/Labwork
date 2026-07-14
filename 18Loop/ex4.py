# Assign num as 7. Display it's factorial using both for and while loops.
num = 7
factorial =1
for i in range(1, num+1):
    factorial = factorial * i
print(f"Factorial of {num} is: {factorial}")

# whileloop
num_1 = 7
factorial_1 = 1
i = 1
while i <= num_1:
    factorial_1 =factorial_1* i
    i = i+1
print(f"Factorial of {num_1} is: {factorial_1}")
