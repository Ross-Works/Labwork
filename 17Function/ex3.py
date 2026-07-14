# Write a function is_palindrome(string) to check if a given string is palindrome or not. Return True if it is palindrome else return False.
def is_pallindrome(string):
    check = string == string[::-1] 
    # string == string[::-1]
    return check

print(is_pallindrome("rara"))

