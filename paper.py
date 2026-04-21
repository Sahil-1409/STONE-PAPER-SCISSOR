import random
def Paper():
    print("You choose paper now it's computer's turn")
    l=["stone","paper","scissor"]
    x=random.choice(l)
    print(f"computer choose:{x}")
    if x=="stone":
        print("you won the game......Yeahhhh!!!!! computer lose*******")
    elif x=="scissor":
        print("ohh!!! better luck next time.....YOU LOSE THE GAME")
    else:
        print("both choose the same!!! game at draw")