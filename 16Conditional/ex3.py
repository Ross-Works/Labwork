# Ask user for three sides of a triangle and display type of triangle in format: This is an isosceles triangle. (Rule: All sides equal => Equilateral, Two sides equal => Isosceles, No sides equal => Scalene)
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))
if a == b == c:
    print("This is an Equilateral triangle.")
elif a == b or b == c or a == c:
    print("This is an Isosceles triangle.")
else:
    print("This is a Scalene triangle.")
