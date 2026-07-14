# Assign str_1 as "Hello", str_2 as "134", str_3 as "##abc123##" and str_4 as " "

str_1 = "Hello"
str_2 = "134"
str_3 = "##abc123##"
str_4 = " "

# Check and display if str_1 has alphabetic characters only.
check = str_1.isalpha()
print(check)

# Check and display if str_1 has numeric characters only.
check = str_1.isdigit()
print(check)

# Check and display if str_2 has alphanumeric characters only.
check = str_2.isalnum()
print(check)

# Check and display if str_4 is empty.
check = str_4.isspace()
print(check)

# Check and display if str_3 starts with abc
check = str_3.startswith('abc')
print(check)

# Check and display if str_3 ends with 3
check = str_3.endswith('3')
print(check)

# Check and display if str_1 starts with He and ends with lo
check = str_1.startswith("He") and str_1.endswith("lo")
print(check)

# Remove leading and trailing # from str_3 and display the result
remove = str_3.strip("#")
print(remove)

# Remove leading # from str_3 and display the result
remove = str_3.lstrip("#")
print(remove)