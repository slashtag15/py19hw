import random
comp=random.randint(1,3)
comc="a"
plyr=int(input("enter your choise(1=sisors,2=papr,3=rock)"))
if plyr==1:
    plyc="sisors"
elif plyr==2:
    plyc="papr"
elif plyr==3:
    plyc="rock"
if plyr==comp:
    print("it's a tie")
elif plyr>comp:
    print("playr wins")
elif plyr<comp:
    print("computer wins")