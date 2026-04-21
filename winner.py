import utils

def winner(user, comp):
    if user > comp:
        print(f"Winner of this Round {utils.round + 1} : User")
        utils.user_wins += 1
        
    elif user < comp:
        print(f"Winner of this Round {utils.round + 1} : Computer")
        utils.comp_wins += 1
        
    else:
        print(f"Winner of this Round {utils.round + 1} : It's a Tie!")
    
    print("")