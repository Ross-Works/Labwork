# Ask user for name and birth year. Calculate and display if he/she can vote in format: Ram, You are [not] eligible for voting. (Note: 18+ people can vote)

user_name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year
if age >= 18:
    print(f"{user_name} You are eligible for voting.")
else:
    print(f"{user_name} You are not eligible for voting.")

