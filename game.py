# ROCK, PAPER AND SCISSOR GAME
import random
'''
1 for rock
-1 for paper
0 for scissor
'''
computer=random.choice([-1,0,1])
youstr=input("Enter your choice:")
youDict={"r":1,"p":-1,"s":0}
reverseDict={1:"rock",-1:"paper",0:"scissor"}
you=youDict[youstr]
print(f"you choose {reverseDict[you]} computer choose {reverseDict[computer]}")
if (computer==you):
    print("Its a draw")
else:
    if(computer==-1 and you==1):
        print("you loose!")
    elif(computer==-1 and you==0):
        print("you win!")
    if(computer==1 and you==-1):
        print("you win!")
    elif(computer==1 and you==0):
        print("you loose!")
    if(computer==0 and you==-1):
        print("you loose!")
    elif(computer==0 and you==1):
        print("you win!")
