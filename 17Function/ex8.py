# Store my_num as [1, 4, 7]. Used map function to calculate cube of each number.
my_num = [1,4,7]
def map_func(num):
    return num ** 3
check_num = list(map(map_func, my_num))
print(check_num)