# Ask user for name, price of three product. Display it in format as:
# Item        Price
# --------------------
# Apple       Rs.   3
# Banana      Rs.  10
# Orange      Rs. 200
# Note: Item is left aligned with width of 12 and price is right aligned with width of 3

item1 = input("Enter first item:")
price1 = input("Enter first item price:")

item2= input("Enter second item:")
price2= input("Enter second item price:")

item3= input("Enter third item:")
price3= input("Enter third item price:")

print(f"{'Item':<12}{'Price':>6}")
print("-"*20)
print(f"{item1:<12}Rs.{price1:>3}")
print(f"{item2:<12}Rs.{price2:>3}")
print(f"{item3:<12}Rs.{price3:>3}")