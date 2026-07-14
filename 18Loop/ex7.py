# Record of student is stored as {'9843': {'course': 'Python', 'name': 'Ram', 'present': False}, {'9844': {'course': 'Java', 'name': 'Shyam', 'present': True}}. Using loop, display name of student who are absent in Python class.
students = {
    '9843': {'course': 'Python', 'name': 'Ram', 'present': False},
    '9844': {'course': 'Java', 'name': 'Shyam', 'present': True}
}
for student_id in students:
    record = students[student_id]

    if record.get('course') == 'Python' and record.get('present') == False:
        print(record.get('name'))