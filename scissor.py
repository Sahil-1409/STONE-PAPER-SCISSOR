import random
def Scissor():
    print("You choose Scissor now it's computer's turn")
    l=["stone","paper","scissor"]
    x=random.choice(l)
    print(f"computer choose:{x}")
    if x=="paper":
        print("you won the game......Yeahhhh!!!!! computer lose*******")
    elif x=="stone":
        print("ohh!!! better luck next time.....YOU LOSE THE GAME")
    else:
        print("both choose the same!!! game at draw")