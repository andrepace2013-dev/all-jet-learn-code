try:
    y=int(input("What is the price of the ticket?         "))
    x=int(input("How many people are you?         "))
    ans=y/x
    print(ans)
except ValueError:
        print("Invalid input")