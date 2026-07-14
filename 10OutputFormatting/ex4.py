# Ask user for name and marks in 3 subject. Display result as: Hari scored 85.5% in exam.
name= input("Enter your name:")
mark1= float(input("Enter first sub marks:"))
mark2= float(input("Enter second sub marks:"))
mark3= float(input("Enter third sub marks:"))
percent = (mark1+mark2+mark3)/3
print(f"{name} scored {percent:.1f}% in exam")      