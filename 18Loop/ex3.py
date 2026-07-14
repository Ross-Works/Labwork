# Assign num_set as {1, 3, 5, 7, 9}. Using loop, find odd numbers and their product

num_set = {1,3,5,7,9}
odd_numbers = set(filter(lambda x:x%2 != 0, num_set))
print(f"Odd numbers: {odd_numbers}")
print(f"Sum of odd numbers : {sum(odd_numbers)}")