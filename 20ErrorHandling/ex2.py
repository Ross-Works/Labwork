# Write a function that takes mass in kg and volume in cubic meter and returns density. Ensure ZeroDivisionError and TypeError is handled.

def calculate_density(mass, volume):
    try:
        density = mass / volume
        return density
    except ZeroDivisionError:
        return "Error: Volume cannot be zero"
    except TypeError:
        return "Error: Mass and volume must be numbers"

print(calculate_density(10,2))
print(calculate_density("ten",2))
print(calculate_density(2,0))