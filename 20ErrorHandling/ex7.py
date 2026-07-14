# You have employee record details in file employee_info.csv. Your company is hosting a party and needs to plan drink logistics. Write a program that reads the employee_info.csv file, calculates each employee's age using the previously defined function, and determines whether the employee is eligible to drink. Then generate a JSON file named drink_logistic.json in the format {"hard_drink": 5, "soft_drink": 5}, based on the number of employees who can drink and those who cannot.
import csv
import json
from ex6 import get_age
from ex5 import can_drink

hard_drink = 0
soft_drink = 0
with open(r"C:\Users\Acer\Downloads\python-advanced-error-handling-dataset\employee_info.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        dob = int(row["DOB"])
        age = get_age(dob)
        user_drink = can_drink(age)
        if user_drink:
            hard_drink =hard_drink+ 1
        else:
            soft_drink = soft_drink+ 1

drink_logistic = {
    "hard_drink": hard_drink,
    "soft_drink": soft_drink
}

with open("drink_logistic.json", "w") as file:
    json.dump(drink_logistic, file)
print(drink_logistic)