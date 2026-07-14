# Store 5 students data in dict as {"9843": {"name": "Rabindra", "age": 30, "course": "Python"}, "9844": {"name": "Hari", "age": 25, "course": "Java"}....}. Save this data in file info.json.
import json
students = {
    "9843": {
        "name": "Rabindra",
        "age": 30,
        "course": "Python"
    },
    "9844": {
        "name": "Hari",
        "age": 25,
        "course": "Java"
    },
    "9845": {
        "name": "Sita",
        "age": 22,
        "course": "C++"
    },
    "9846": {
        "name": "Gita",
        "age": 24,
        "course": "JavaScript"
    },
    "9847": {
        "name": "Ram",
        "age": 28,
        "course": "Data Science"
    }
}
with open("info.json", "w") as file:
    json.dump(students, file)

print("Student data has been saved to info.json")