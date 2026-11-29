n=int(input("Type a number         "))
if n<0:
    print("Negitive")
elif n>0:
    print("Positive")
elif n==0:
    print("Zero")
if n%2==0:
    print("Even")
elif n%2!=0:
    print("Odd")
if n%3==0 and n%5==0:
    print("Divisible by both 3 and 5")