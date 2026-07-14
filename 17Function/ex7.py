# Store my_num as [1, 4, 7, 9, 12, 18]. Used filter function to select multiple of 3.
my_num = [1,4,7,9,12,18]

def multiple_of(num):
   return num%3 == 0

filter_num = list(filter(multiple_of, my_num))
print(filter_num)