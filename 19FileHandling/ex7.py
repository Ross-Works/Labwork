# Read file 2022-01-03.csv and display records as list of list.
import csv
path = r"C:\Users\Acer\Downloads\python-advanced-file-handling-dataset\2022-01-03.csv"   
  
records = []
with open(path, "r") as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        records.append(row)

print(records)
