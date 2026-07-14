# Assign translation_dict as {'hello': 'hola', 'thank you': 'gracias', 'goodbye': 'adios', ...}. Ask user to input a word in English and display its translation in Spanish. If word is not found, display Translation not found
# Translation dictionary
translation_dict = {
    'hello': 'hola',
    'thank you': 'gracias',
    'goodbye': 'adios',
    'please': 'por favor',
    'yes': 'sí',
    'no': 'no'
}
ask_user = input("Enter the English word you want to translate: ").lower()
record_detail = translation_dict.get(ask_user, "Not found")
print(f"Translation of '{ask_user}' is: {record_detail}")

# Using range function, generate a list of even numbers from 0 to 20 and display the result
num_list = tuple(range(0,21,2))
print(num_list)

# Using range, generate and display multiplicate of 3 from 30 to 1 in descending order
num_list1 = tuple(range(30,-1,-3))
print(num_list1)
