# Write a function get_simple_interest(principal, rate, time) to calculate and return simple interest based on given principal, rate and time.
def get_simple_interest(principal, rate, time):
    simple_interest = (principal*rate*time)/100
    print(f"Simple interest is: {simple_interest:.2f}")
    

get_simple_interest(100,2,5)