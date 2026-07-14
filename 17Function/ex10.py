# Write a function get_product_remainder(num_1, num_2) that returns product and remainder of two numbers

def get_product_remainder(num_1,num_2):
    product = num_1*num_2
    remainder = num_1%num_2 
    print(f"The product of two num is: {product}")
    print(f"The remainder of two num is: {remainder}")
    return product,remainder
get_product_remainder(25,2)