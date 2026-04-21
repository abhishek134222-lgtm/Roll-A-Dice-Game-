from roll_dice import roll_dice
from status import status
def main():
    print("      Welcome to the Game of Luck !!!      ")
    print("        --- Roll A Dice Game ---           ")
    print("")
# In Future I will add some more features to this game like : Player Vs Player, Player Vs Computer with different levels of difficult   
    print("This is a Player Vs Computer Game ")
    print("")
    
    
    while True:
        print("Enter 1 to Start the Game ")
        print("Enter 2 to Check and Compare Game current Status")
        print("Enter 3 to Exit the Game ")

        choice = int(input("Enter your Choice : "))
        print("")
        if choice == 1: roll_dice()

        elif choice == 2: status()

        elif choice == 3:
            break

        else: print("Invalid Input !!!")

main()