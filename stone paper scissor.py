'''
1 for stone
-1  for paper
0 for scissors
'''
import random


computer = random.choice([1, -1, 0])
youstr = input("Enter your choice : ")
youDict = {"stone": 1, "paper": -1, "scissors": 0}
you = youDict[youstr]
reverseDict = {1: "stone", -1: "paper", 0: "scissors"}

# by now we have computer and you both in number form
print(f"computer choose {reverseDict[computer]}")

if(computer == you):
    print("Draw")
else:
    if(computer == 1 and you == -1):
        print("you wins" )

    elif(computer == -1 and you == 0): 
        print("you wins" ) 
    elif(computer == 0 and you == -1): 
        print("computer wins" ) 
    elif(computer == -1 and you == 1):  
        print("Computer wins" )
    elif(computer == 1 and you == -1):  
        print("you wins" )
    elif(computer == 1 and you == 0):   
         print("computer wins" )
    elif(computer == 0 and you == 1):   
         print("you wins" )
    else:       
        print("something wrong")



# if({computer - you} == -1 or {computer - you} == 1):
#     print("you lose")
# else:
#     print("you win")