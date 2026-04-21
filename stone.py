import random
def Stone():
    print("You choose Stone now it's computer's turn")
    l=["stone","paper","scissor"]
    x=random.choice(l)
    print(f"computer choose:{x}")
    if x=="scissor":
        print("you won the game......Yeahhhh!!!!! computer lose*******")
    elif x=="paper":
        print("ohh!!! better luck next time.....YOU LOSE THE GAME")
    else:
        print("both choose the same!!! game at draw")

