# Create a function get_age that calculates and returns age on passing birth year. Note: You need to raise appropriate exception if birth year is in invalid format or if in future. age that is returned by function has to be integer.


# def get_age(birth_year):
#     current_year = 2026
    # if type(age) != int:   
    #     raise TypeError("Age must be an integer")
#     try:
#         birth_year = int(birth_year)
#     except:
#         raise TypeError("Invalid birth year format")

#     if birth_year > current_year:
#         raise ValueError("Birth year cannot be in future")

#     return current_year - birth_year



def get_age(birth_year):
    current_year = 2026  

    if not isinstance(birth_year, int):
        raise TypeError("Birth year must be an integer")

    if birth_year > current_year:
        raise ValueError("Birth year cannot be in future")

    age = current_year - birth_year
    return int(age)


# print(get_age(2005))     
print(get_age("2005"))   
# print(get_age("abcd"))   
print(get_age(2030))    