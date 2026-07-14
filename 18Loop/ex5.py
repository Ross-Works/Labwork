# Assign list with numbers. Find the second largest number in it using for loop.
numbers = [12, 45, 7, 89, 34, 44]
largest = 0
for num in numbers:
    if num > largest:
        largest = num
second = 0
for num in numbers:
    if num > second and num != largest:
        second = num
print(f"Second largest: {second}")