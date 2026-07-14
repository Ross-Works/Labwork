# Create a csv file std_1.csv with columns: Name, Age, Grade. Add 5 records to it using list of list.
import csv
students = [
    ["Name", "Age", "Grade"],          
    ["Roshan", 22, "A"],
    ["Sita", 21, "B+"],
    ["Ram", 23, "A-"],
    ["Hari", 22, "B"],
    ["Gita", 20, "A"]
]

with open("std_1.csv", "w") as file:
    writer = csv.writer(file)
    writer.writerows(students)

