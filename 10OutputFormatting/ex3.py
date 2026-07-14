# Ask user for current year, month and day. Display it in format: Today's Date: 2023-03-12
year = input("Enter current year:")
month =input("Enter current month:")
day = input("Enter current day:")
print(f"Today's Date:{year}-{month:0>2}-{day:0>2}")