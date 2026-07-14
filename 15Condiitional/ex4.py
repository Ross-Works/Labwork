# Ask user for string and check if it's palindrome in format: "madam" is [not] a palindrome

user_input = input("Enter a string: ")
if user_input==user_input[::-1]:
    print(f"{user_input} is pallindrome")
else:
    print(f"{user_input} is not pallindrome")
