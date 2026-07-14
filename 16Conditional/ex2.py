# Ask user for birth year and display life stage in format: You are a teenager. (Rule: 0-12 => Child, 13-19 => Teenager, 20-59 => Adult, 60+ => Senior)
birth_year = int(input("Enter your birth year: "))
current_year = 2026
age = current_year - birth_year
if age >= 0 and age <= 12:
    print("You are a Child.")
elif age >= 13 and age <= 19:
    print("You are a Teenager.")
elif age >= 20 and age <= 59:
    print("You are an Adult.")
elif age >= 60:
    print("You are a Senior.")
else:
    print("Invalid birth year entered.")
