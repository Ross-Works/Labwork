# Create a Rock, Scissor, Paper game. Computer chooses one randomly & ask user for input. Display You Win/Loose depending on game logic. [Ask user if he wants to replay]
import random

while True:
    choices = ["rock", "paper", "scissor"]
    computer = random.choice(choices)
    user = input("Enter rock, paper or scissor: ").lower()
    print(f"Computer chose: {computer}")
    if user == computer:
        print("Match Draw")
    elif (user == "rock" and computer == "scissor") or (user == "paper" and computer == "rock") or (user == "scissor" and computer == "paper"):
        print("You Win")
    else:
        print("You Loose")

    replay = input("Do you want to replay? (yes/no): ").lower()
    if replay != "yes":
        print("Game Over")
        break