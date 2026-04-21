import utils
import random as r
import dice_elements
from winner import winner 

def roll_dice():
    
    user = r.choice(dice_elements.dice_elements)
    comp = r.choice(dice_elements.dice_elements)
    utils.user_got.append(user)
    utils.comp_got.append(comp)
    print("")
    print("User got     :", user)
    print("Computer got :", comp)
    print("") 
    winner(user, comp)
    utils.round += 1
    