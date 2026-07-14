# Store my_num as [1, 5, 7, 9]. Used reduce function to calculate product of these.
my_num = [1,5,7,9]
def product(num_1,num_2):
    return num_1*num_2
from functools import reduce
check = reduce(product, my_num)
print(check)
    