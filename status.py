import utils

def sum_user():
    total = 0
    for i in utils.user_got:
        total += i
    return total

def sum_comp():
    total = 0
    for i in utils.comp_got:
        total += i
    return total

def status():
    print("Current Status of the Game : ")
    print("")
    print("Total Rounds Played : ", utils.round)
    print("Player's Score : ", utils.user_wins)
    print("Computer's Score : ", utils.comp_wins)
    if utils.user_wins > utils.comp_wins:
        print("Current Leader :", "User")
    elif utils.user_wins < utils.comp_wins:
        print("Current Leader :", "Computer")
    else:
        print("Current Leader :", "It's a Tie!")
    print("")
    user_total = sum_user()
    comp_total = sum_comp()
    print("Total Score of Player : ", user_total)
    print("Total Score of Computer : ", comp_total)
    print("")
    print("")