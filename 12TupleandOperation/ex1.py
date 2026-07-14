# Store Employee's salary as: (20000, 25000, 30000) and name as ('Rabindra', 'Bob', 'Charlie')
# Find and display total number of employees
Employee_salary = (20000, 25000, 30000)
User_name = ('Rabindra', 'Bob', 'Charlie')
total = len(User_name)
print(f"The total number of employees is {total}")

# Find and display total, average, highest and lowest salary of employees
total_salary = sum(Employee_salary)
print(f"Total salary is {total_salary}")

average_salary = total_salary / len(User_name)
print(f"The average salary is {average_salary}")

highest_salary = max(Employee_salary)
print(f"Highest salary is {highest_salary}")

lowest_salary = min(Employee_salary)
print(f"Lowest salary is {lowest_salary}")

# Name of employee with highest salary
highest_1 = max(Employee_salary)
high_sal = Employee_salary.index(highest_1)
print(high_sal)
print(User_name[high_sal])
print(f"{User_name[high_sal]} has highest salary i.e {highest_1}")

# Name of employee with lowest salary
lowest_1 = min(Employee_salary)
low_sal = Employee_salary.index(lowest_1)
print(User_name[low_sal])
print(f"{User_name[low_sal]} has lowest salary i.e {lowest_1}")

# Number of employees with salary 25000
salary_check = Employee_salary.count(25000)
print(f"The number of employee with salary 25000 is {salary_check}")

# Update salary at index 1 to 35000 and display updated salary tuple
salary_list = list(Employee_salary)
salary_list[1] = 35000
updated_salary = tuple(salary_list)
print(updated_salary)

# Unpack employee name and salary tuples into separate variables and display them
name_1 , name_2, name_3 = User_name
salary_1, salary_2, salary_3 = updated_salary

print(f"Employee 1: {name_1}: {salary_1}")
print(f"Employee 1: {name_2}: {salary_2}")
print(f"Employee 1: {name_3}: {salary_3}")

# zip employee name and salary tuples into a single list of tuples and display it
combine_zip =zip (User_name, Employee_salary)
# print(combine_zip)
print(tuple(combine_zip))