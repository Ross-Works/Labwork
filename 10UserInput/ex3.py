# Ask user for mass and length of a cube. Calculate and display its density (d = m/v)
mass = float(input("Enter mass:"))
length = float(input("Enter length:"))
volume = length ** 3
density = mass / volume
print(f"The density of cube is {density:.2f}")
