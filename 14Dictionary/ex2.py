# Courses offered by college is stored in dictionary as 'course': ['DS', 'SQL', 'Python'], 'duration': [40, 50, 60]. Check if Python is offered in college
college_courses = {
    'course': ['DS', 'SQL', 'Python'],
    'duration': [40, 50, 60]
}
check_python = 'Python' in college_courses['course']
print(check_python)

# College_1 has course as {'python': {'duration': 3, 'type': 'basic'}, 'java': {'duration': 4, 'type': 'medium'}}. College_2 has course as {'multimedia': {'duration': 2, 'type': 'basic'}, 'javascript': {'duration': 5, 'type': 'advanced'}}. College_1 acquired College_2. Update College_1 course with College_2's and display the updated result
# College 1 courses
college_1 = {
    'python': {'duration': 3, 'type': 'basic'},
    'java': {'duration': 4, 'type': 'medium'}
}
college_2 = {
    'multimedia': {'duration': 2, 'type': 'basic'},
    'javascript': {'duration': 5, 'type': 'advanced'}
}
college_1.update(college_2)
print(f"Updated College_1 courses: {college_1}")

