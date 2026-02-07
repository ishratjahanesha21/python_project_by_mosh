# rock,paper,scissor game
import random   
options=["rock","paper","scissor"]
while True:
    user_choice=input("Enter your choice (rock/paper/scissor) or 'quit' to exit: ")
    if user_choice.lower()=="quit" or user_choice.lower()=="exit":
        print("Thanks for playing!")
        break
    if user_choice.lower() not in options:
        print("Invalid choice. Please choose rock, paper, or scissor.")
        continue
    computer_choice=random.choice(options)
    print(f"Computer chose: {computer_choice}")
    if user_choice.lower()==computer_choice:
        print("It's a tie!")
    elif (user_choice.lower()=="rock" and computer_choice=="scissor") or \
         (user_choice.lower()=="paper" and computer_choice=="rock") or \
         (user_choice.lower()=="scissor" and computer_choice=="paper"):
        print("You win!")
    else:
        print("You lose!")