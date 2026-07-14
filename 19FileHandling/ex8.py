# Read file 2022-01-03.csv and display records as list of dict.
import csv

path = r"C:\Users\Acer\Downloads\python-advanced-file-handling-dataset\2022-01-03.csv"
records = []
with open(path, "r") as file:
    csv_reader = csv.DictReader(file)   
    for row in csv_reader:
        records.append(dict(row))       

print(records)
