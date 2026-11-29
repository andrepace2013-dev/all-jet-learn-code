import random
c=0
n=random.randint(1,100)
while True:
    g=int(input("Guess a number from 1-100.           "))
    if g>n:
        print("Too high")
        c=c+1
    elif g<n:
        print("Too low")
        c=c+1
    else:
        print("Congradulaions you huessed the number!!!")
        print(f"Took you, {c}, attempts!!!")