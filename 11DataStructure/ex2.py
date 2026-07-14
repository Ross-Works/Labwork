# Assign marks in five subjects to mark_list and subject names in subject_list. Display:
# total, average, highest and lowest marks obtained by student
mark_list = [79,82.5,89,66,91]
subject_list = ['Math','Science','English','Social','Nepali']
total = sum(mark_list)
average = total / len(subject_list)
highest = max(mark_list)
lowest = min(mark_list)

print(f"Total marks obtained is {total}")
print(f"Average marks obtained is {average:.2f}")
print(f"Highest marks obtained is {highest}")
print(f"Lowest marks obtained is {lowest}")

# Change name of 2nd subject (1st index) to Python and display updated list
subject_list[1] = "Python"
print(subject_list)

# Marks obtained in subject at 3rd position (2nd index) as Mark obtained in English is 89
subject = subject_list[2]
marks = mark_list[2]
print(f"Marks obtained in {subject} is {marks}")

# Marks obtained in subject at second last position with similar format as above.
subject = subject_list[-2]
marks = mark_list[-2]
print(f"Marks obtained in {subject} is {marks}")

# Marks obtained in last two subjects
subject = subject_list[-2:]
marks = mark_list[-2:]
print(f"Marks obtained in {subject[0]} is {marks[0]}")
print(f"Marks obtained in {subject[1]} is {marks[1]}")

# Marks in first three subjects
subject = subject_list[0:3]
marks = mark_list[0:3]
print(f"Marks obtained in {subject[0]} is {marks[0]}")
print(f"Marks obtained in {subject[1]} is {marks[1]}")
print(f"Marks obtained in {subject[2]} is {marks[2]}")

# Name of subject in which student scored highest marks
highest = max(mark_list)
print(highest)  #check

index_highest = mark_list.index(highest)
print(index_highest)  #check
print(subject_list[index_highest])  #check

print(f"Highest marks obtained in {subject_list[index_highest]} is {highest}")

# Name of subject in which student scored lowest marks
lowest = min(mark_list)

index_lowest = mark_list.index(lowest)
print(subject_list[index_lowest])
print(f"Lowest marks obtained in {subject_list[index_lowest]} is {lowest}")

# Number of subjects in which student scored 80
count_marks80 = mark_list.count(80)
print(f"Number of subjects in which student scored 80 is {count_marks80}")
