# Create a guessing game. Computer has to randomly select a number between 1 to 10 and then ask user to guess it. If user guesses correctly display Congratulations!! You Win else display, You Loose. Number was {num}.

import random
num = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))
if guess == num:
    print("Congratulations!! You Win")
else:
    print(f"You Loose. Number was {num}.")