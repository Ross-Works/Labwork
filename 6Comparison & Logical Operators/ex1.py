# Assign your age to variable my_age and:
# Check if your age 16
# Check if your age is not 70
# Check if you are a child (age less than 13)
# Check if you are an adult (age 20 or above)
# Check if you are eligible to vote (18+ can vote)
# Check if you are a teenager (age between 13 and 19)
# Check if you lie on passive population (below 5 and over 65 considered passive)
# Check if you are eligible for driving license (age between 18 and 65)

my_age = 27

is_age = my_age  == 16
print(is_age)

is_age = my_age != 70
print(is_age)

is_child = my_age < 13
print(is_child)

is_adult = my_age >= 20
print(is_adult)

to_vote = my_age >= 18
print(to_vote)

teen_age = my_age >=13 and my_age <= 19
print(teen_age)

passive_age = my_age < 5 or my_age >65
print(passive_age)

drive_age = my_age >=18 and my_age <=65
print(drive_age)