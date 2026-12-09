from random import choice
pc = choice(["rock", "paper", "scissors"])
player = input("type paper, rock, or scissors:").lower()
winRule = {"rock":"scissors",
           "scissors":"paper",
           "paper":"rock"}
print("it's a tie") if pc == player else print("you win") if winRule[player] == pc else print("you lose")
print(f"The computer choice was {pc}")
