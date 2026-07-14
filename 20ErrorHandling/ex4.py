# Write a function get_third_element that accepts a list and returns the third element. Ensure IndexError is handled.
def third_element(items):
    try:
        return items[2]   
    except IndexError:
        return "IndexError: List has less than 3 elements"

my_list = [10, 20, 30, 40]
print(third_element(my_list))

my_list = [10, 20]
print(third_element(my_list))