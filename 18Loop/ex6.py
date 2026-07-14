# Assign set as {1, 4, 5, 7, 8, 12}. Generate new list evaluated_data using for loop such that odd number is doubled and even number is tripled. If you encounter 4, skip evaluation for this and it you see 8, stop the loop.
num_set = {1,4,5,7,8,12}

for num in num_set:
    if num == 8:
        break
    elif num ==4:
        continue
    elif num%2 == 0:
        print(num*3)
    else:
        print(num*2)
