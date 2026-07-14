# Write a function get_rectangle_area_perimeter(length, width) to calculate and return area and perimeter of a rectangle based on length and width.
def get_rectangle_area_perimeter(length,width):
    calculate_area = length*width
    calculate_perimeter=2*(length+width)
    print(f"The area of rectangle is: {calculate_area}")
    print(f"The perimeter of rectangle is: {calculate_perimeter}")

get_rectangle_area_perimeter(100,5)