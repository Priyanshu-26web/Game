"""
WORKFLOW PF PROJECT:
1- Input from the user(Rock ,Paper ,Scissor)
2-Computer choice (Coumputer will choose randomly not conditionally)
3-Result print

Cases:
A- Stone
Stone - Stone = tie
Stone - Paper = Paper win 
Stone - Scissor = Stone win


B- Paper
Paper - Stone = Paper win 
Paper - Paper = tie
Paper - Scissor = Scissor win


C- Scissor 
Scissor - Stone = Stone win
Scissor - Paper = Scissor win 
Scissor - Scissor = tie

"""
import random

item_list = ["Stone", "Paper", "Scissor"]

user_choice = input("/nEnter Your Move = Stone, Paper, Scissor ").capitalize()
computer_choice = random.choice(item_list)

print(f"User choice = {user_choice}, Computer choice = {computer_choice}")

if user_choice == computer_choice:
    print("It's a tie!")

elif user_choice == "Stone":
    if computer_choice == "Paper":
        print("Computer wins!")
    else:
        print("User wins!")

elif user_choice == "Paper":
    if computer_choice == "Scissor":
        print("Computer wins!")
    else:
        print("User wins!")

elif user_choice == "Scissor":
    if computer_choice == "Stone":
        print("Computer wins!")
    else:
        print("User wins!")
 








