# Ask user for name, age and salary. Display if user is eligible for a loan in format: Ram, You are [not] eligible for loan. (Eligibility Rule: Age between 21 and 60, salary at least 30K)
user_name = input("Enter your name:")
user_age = int(input("Enter your age:"))
user_salary = int(input("Enter your salary:"))

if user_age>=21 and user_age<=60 and user_salary >=30000:
    print(f"{user_name}, You are eligible for loan.")
else:
    print(f"{user_name}, You are not eligible for loan.")