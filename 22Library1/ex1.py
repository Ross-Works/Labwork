# Find HCF and LCM of list of numbers using math library.

import math

numbers = [12, 18, 24]

hcf = numbers[0]
lcm = numbers[0]

for num in numbers[1:]:
    hcf = math.gcd(hcf, num)
    lcm = math.lcm(lcm, num)

print(f"Numbers: {numbers}")
print(f"HCF = {hcf}")
print(f"LCM = {lcm}")