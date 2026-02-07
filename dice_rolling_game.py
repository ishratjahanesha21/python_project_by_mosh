# ask: roll the dice?
# if yes, roll the dice and show the result
# if no, end the game
import random   
while True:
    option=input("Do you want to roll the dice? (yes/no) ")
    if option.lower()=="yes":
        dice_roll=random.randint(1,6)
        dice_roll1=random.randint(1,6)
        print(f"You rolled a {dice_roll} and a {dice_roll1}!")
    elif option.lower()=="no":
        print("Thanks for playing! Goodbye!")
        break
    else:        print("Invalid input. Please enter 'yes' or 'no'.")