import math

class Point:
    def __init__(self, x_coordinate, y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate

  
    def dist_from_origin(self):
        return math.sqrt(self.x_coordinate**2 + self.y_coordinate**2)

    def __add__(self, other):
        return Point(
            self.x_coordinate + other.x_coordinate,
            self.y_coordinate + other.y_coordinate
        )


    def __sub__(self, other):
        return Point(
            self.x_coordinate - other.x_coordinate,
            self.y_coordinate - other.y_coordinate
        )

    def __str__(self):
        return f"P({self.x_coordinate}, {self.y_coordinate})"

 
    def __lt__(self, other):
        return self.dist_from_origin() < other.dist_from_origin()

    def __gt__(self, other):
        return self.dist_from_origin() > other.dist_from_origin()

    def __le__(self, other):
        return self.dist_from_origin() <= other.dist_from_origin()

    def __ge__(self, other):
        return self.dist_from_origin() >= other.dist_from_origin()

    def __eq__(self, other):
        return self.dist_from_origin() == other.dist_from_origin()

    def __ne__(self, other):
        return self.dist_from_origin() != other.dist_from_origin()


p_1 = Point(3, 4)
p_2 = Point(1, 2)

print(f"{p_1}")
print(f"{p_2}")

p_3 = p_1 + p_2
print(f"{p_3}")

print(f"Distance of p_1: {p_1.dist_from_origin()}")
print(f"Distance of p_2: {p_2.dist_from_origin()}")

print(f"p_1 > p_2 : {p_1 > p_2}")
print(f"p_1 < p_2 : {p_1 < p_2}")
print(f"p_1 >= p_2 : {p_1 >= p_2}")
print(f"p_1 <= p_2 : {p_1 <= p_2}")
print(f"p_1 == p_2 : {p_1 == p_2}")
print(f"p_1 != p_2 : {p_1 != p_2}")