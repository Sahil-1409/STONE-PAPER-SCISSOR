0from paper import Paper
from stone import Stone
from scissor import Scissor





def stone_paper_scissor():
    while True: 
        print("\n1. Stone")
        print("\n2. paper")
        print("\n3. Scissor")
        print("\n4. Exit")


        choice=int(input("enter your choice:"))

        if choice==1: Stone()
        elif choice==2: Paper()
        elif choice==3: Scissor()
        elif choice==4: 
            print("Thank you for playing our game Stone Paper Scissor.Hope you Enjoyed the game.")
            break
            
stone_paper_scissor()