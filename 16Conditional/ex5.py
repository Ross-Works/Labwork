# Ask user for hour of the day (0-23) and display appropriate greeting in format: Good Morning. (Rule: 5-12 => Good Morning, 12-17 => Good Afternoon, 17-21 => Good Evening, 21-5 => Good Night, else invalid time)
hour = int(input("Enter hour of the day (0-23): "))
if hour >= 5 and hour < 12:
    print("Good Morning.")
elif hour >= 12 and hour < 17:
    print("Good Afternoon.")
elif hour >= 17 and hour < 21:
    print("Good Evening.")
elif (hour >= 21 and hour <= 23) or (hour >= 0 and hour < 5):
    print("Good Night.")
else:
    print("Invalid time entered.")
