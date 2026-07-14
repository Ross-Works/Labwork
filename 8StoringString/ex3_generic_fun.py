# Create a variable str_1 that stores Hello, str_2 that stores World and:

# Display HelloWorld by concatenating both strings.
str_1 = 'Hello'
str_2 = 'World'
concat_str = str_1+str_2
print(concat_str)

# Assign greetings variable as Hello World by concatenating both strings and display it.
greetings = str_1+' '+str_2
print(greetings)

# Assign my_str as HelloHelloHello using str_1 repetition.
my_str = str_1 *3
print(my_str)

# Find and display number of characters in string my_str.
length = len(my_str)
print(length)

# Change value of greetings variable to uppercase and display it.
display = greetings.upper()
print(display)

# Change value of greetings variable to lowercase and display it.
display = greetings.lower()
print(display)

# Change value of greetings variable to title case and display it.
display = greetings.title()
print(display)

# Swap the case of characters in greetings variable and display it.
display = greetings.swapcase()
print(display)