# Assign file_name as report_2026.pdf. Split and display file name and extension.
file_name = 'report_2026.pdf'
split_name = file_name.split(".")
print(split_name)

# Store my_date as 2026-03-05. Split it into list of year, month, day and display result
my_date = "2026-03-05"
split_date = my_date.split('-')
print(split_date)

# Store my_str as PYTHON. Use join function to display P.Y.T.H.O.N
my_str = "PYTHON"
join_str= ".".join(my_str)
print(join_str)

# Store laptop_names as ['Dell', 'HP', 'Mac']. Use join function to display Dell-HP-Mac
laptop_names = ['Dell', 'HP', 'Mac']
join_names = "-".join(laptop_names)
print(join_names) 

# Assign str_1 as Hello, World!. Replace World with Python and display the result.
str_1 = 'Hello, World!'
replace_word = str_1.replace('World','Python')
print(replace_word)

# Assign str_2 as 2026-03-01.csv. Replace - with / and display the result.
str_2 = "2026-03-01.csv"
replace_word = str_2.replace('-','/')
print(replace_word)

# Assign str_3 as Pineapple. Find at which index apple starts and display the result.
str_3 = "Pineapple"
find_index = str_3.find("apple")
print(find_index)

# Assign my_name as your name. Count the number of vowels in it and display the result.
my_name = "EDUcation"
my_name = my_name.lower()
count_vowels = (my_name.count("a")+ my_name.count("e")+my_name.count("i")+my_name.count("o")+my_name.count("u"))
print(count_vowels)


#checking for input if it is given capital
# my_name = "AWesOme"
# count_vowels = (my_name.lower().count("a") +my_name.lower().count("e") +my_name.lower().count("i") +my_name.lower().count("o") +my_name.lower().count("u"))
# print(count_vowels)


# Assign my_str as Hello, World!. Count and display occurrence of letter l in it.
my_str = 'Hello, World!'
count_word = my_str.count('l')
print(count_word)