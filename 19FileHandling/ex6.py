# Create a csv file std2.csv with columns: Name, Age, Grade. Add 5 records to it using list of dict.
import csv
students = [
    {"Name": "Roshan","Age": 22, "Grade": "A"},
    {"Name": "Sita", "Age": 21, "Grade": "B+"},
    {"Name": "Ram", "Age": 23, "Grade": "A-"},
    {"Name": "Hari","Age": 22, "Grade": "B"},
    {"Name": "Gita","Age": 20, "Grade": "A"}
]
with open("std2.csv", "w", newline="") as file:
    fieldnames = ["Name", "Age", "Grade"] 
    writer = csv.DictWriter(file, fieldnames=fieldnames) 

    writer.writeheader()        
    writer.writerows(students)
