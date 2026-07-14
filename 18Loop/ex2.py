# Assign num_tuple as (1, 4, 7, 12, 20). Using loop, find even numbers and their sum

num_tuple = (1,4,7,12,20)
even_num = 0
for num in num_tuple:
    if num % 2 == 0:
        print(num)
        even_num = even_num + num
    
print(f"Sum of even numbers: {even_num}")
    


# num_tuple = (1,4,7,12,20)
# even_numbers = tuple(filter(lambda x: x%2==0, num_tuple))
# print(f"Even numbers: {even_numbers}")
# print(f"Sum of even numbers: {sum(even_numbers)}")