# Ask user for length in feet and convert and display its value in meter (1 ft = 0.3048 m)
length_in_feet = float(input("Enter length in feet:"))
in_meter = 0.3048
length_in_meter = length_in_feet * in_meter
print(f"The enterd length is of {length_in_meter:.4f} meter.")
