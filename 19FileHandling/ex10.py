# Load info.json file. Convert the data in list of dictionary like [{"phone": "9843", "name": "Rabindra", "age": 30, "course": "Python"}, ....]. Save coverted data in info.csv file.
import json
import csv


with open("info.json", "r") as file:
    students = json.load(file)

student_list = []

for phone, details in students.items():
    details["phone"] = phone
    student_list.append(details)

print(student_list)

with open("info.csv", "w") as file:
    fieldnames = ["phone", "name", "age", "course"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(student_list)

print("Data has been saved to info.csv")