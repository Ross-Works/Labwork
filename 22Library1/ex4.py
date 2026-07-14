from datetime import datetime
from datetime import date

dob = input("Enter your date of birth (YYYY-MM-DD): ")

dob_dt = datetime.strptime(dob, "%Y-%m-%d")
today = date.today()

birth_day = dob_dt.strftime("%A")
print(f"You were born on {birth_day}")

age = (today - dob_dt.date()).days
years = age // 365
months = (age % 365) // 30
days = (age % 365) % 30

print(f"Age: {years} years, {months} months, {days} days")

next_birthday = datetime.strptime(f"{today.year}-{dob_dt.month}-{dob_dt.day}", "%Y-%m-%d").date()

if next_birthday < today:
    next_birthday = datetime.strptime(f"{today.year + 1}-{dob_dt.month}-{dob_dt.day}", "%Y-%m-%d").date()

days_left = (next_birthday - today).days

print(f"Days until next birthday: {days_left}")