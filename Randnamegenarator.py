import random
while True:
    choice=int(input("Do you want a random name (1) or one based of your name (2) or stop (3)       "))
    if choice==1:
        f=input("enter first name       ") 
        l=input("enter last name        ")
        prefix=["cool", "nuke", "king", "star","hat","_","(:", "_", "hat", "6^_^7","|","0_0"]
        u2= random.choice (prefix)+random. choice(["_","."])+l[1:3]+f
        print(u2)
    elif choice==2:
        pre=["(:", "_", "hat", "6^_^7","|","0_0"]
        pre2=["Andre","Jimmy","timmy","Jeffry","John","BOB","Ben","Jack","Jacob","Jean","Zain","Jim"]
        u3= random.choice (pre)+random. choice (pre2)+random. choice(["_","."])+random.choice(pre2)
        print (u3)
    elif choice==3:
        print("Stopped")
        break