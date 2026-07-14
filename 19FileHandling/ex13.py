# Convert the file election_result.json in csv format and save it as election_result.csv
import json
import csv


with open(r"C:\Users\Acer\Downloads\python-advanced-file-handling-dataset\election_result.json", "r", encoding="utf-8") as file:
    data = json.load(file)

with open("election_result.csv", "w", newline="", encoding="utf-8") as file:
    field_names = data[0].keys()

    writer = csv.DictWriter(file, fieldnames=field_names)
    writer.writeheader()
    writer.writerows(data)

print("Data has been saved to election_result.csv")