# Write a function that takes a string and returns number of lowercase characters in it. Ensure TypeError is handled.
def count_lowercase(text):
    try:
        count=0
        for char in text:
            if char.islower():
                count = count +1
        return count
    except TypeError:
        return "Input must be a string"
    
print(count_lowercase("Hello MessiroNaldo"))
print(count_lowercase(12345))