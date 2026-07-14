# Store a fruits names in a list. Generate a new list from it such that if fruit name starts with a/A then it has to be converted to uppercase else it has to be converted to lowercase. Use both for loop and list comprehension.
fruits = ["Apple", "Banana", "Berry", "Mango", "Strawberry", "Orange"]

new_list = []
for fruit in fruits:
    if fruit[0].lower() == 'a':
        new_list.append(fruit.upper())
    else:
        new_list.append(fruit.lower())

print(new_list)
