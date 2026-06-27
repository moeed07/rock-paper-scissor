import random

choices = ["rock", "paper", "scissors"]
while True:
    user = input("Enter Rock, Paper, Scissors or End to quit: ").strip().lower()
    if user == "end":
        print("Thanks for playing!")
        break
    if user not in choices:
        print("Invalid Input!")
        print()
        continue
    computer = random.choice(choices)
    print("You chose:", user.capitalize())
    print("Computer chose:", computer.capitalize())
    if user == computer:
        print("It's a Draw!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")
    else:
        print("Computer Wins!")
    print()