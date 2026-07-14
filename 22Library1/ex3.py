import math

x_degree = [0, 45, 90, 180]

for x in x_degree:
    rad = math.radians(x)

    print(f"Angle = {x}°")
    print(f"sin({x}) = {math.sin(rad)}")
    print(f"cos({x}) = {math.cos(rad)}")
    print(f"tan({x}) = {math.tan(rad)}")
    print()