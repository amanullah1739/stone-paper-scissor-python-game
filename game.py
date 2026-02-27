def game(p1,p2):
    
    if p1 == "stone" and p2 == "scissor":
        return "player 1"
    elif  p1 == "paper" and p2 == "stone":
        return "player 1"
    elif p1 == "scissor" and p2 == "paper":
        return "player 1"
    else:
        return "player 2"
        
def result():
    p1 = input("player 1 :  ")
    p2 = input("player 2 :  ")
    print(f"{game(p1,p2)} wins")
    
    
result()
