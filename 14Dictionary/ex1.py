# Assign student_info as {'name': 'Ram', 'age': 22, 'grade': 'A', 'courses': ['DS', 'SQL']}

# Find and display student's name, age, grade and courses enrolled with proper formatting
student_info = {
    'name': 'Ram',
    'age': 22,
    'grade': 'A',
    'courses': ['DS', 'SQL']
}
print(f"Name of a student is {student_info['name']}")
print(f"Age of {student_info['name']} is {student_info['age']}")
print(f"Grade of {student_info['name']} is {student_info['grade']}")
print(f"Courses involved by {student_info['name']} is {student_info['courses']}")

# Update student's grade to 'A+' and display updated dictionary
student_info['grade'] = "A+"
print(student_info)

# Add 'level' key with value 'Beginner' and display updated dictionary
student_info["level"] = "Beginner"
print(student_info)


# Add one more course 'Python' to student's courses and display updated dictionary
student_info = {
    'name': 'Ram',
    'age': 22,
    'grade': 'A',
    'courses': ['DS', 'SQL']
}
student_info['courses'].append('Python')
print(student_info)


# Remove age from student information and display updated dictionary
removed_val = student_info.pop("age")
print(student_info)

# Check if 'address' key is present in student information
is_present = "address" in student_info.keys()
print(is_present)

# Find and display total number of items in student information
print(len(student_info))

# Create a copy of this dictionary, update name to 'Bob', grade to 'B' and display both dictionary
student_info1_copy = student_info.copy()
student_info1_copy["name"] = "Bob"
student_info1_copy["grade"] = "B"

print(f"Original dictionary: {student_info}")
print(f"Copied dictionary: {student_info1_copy}")