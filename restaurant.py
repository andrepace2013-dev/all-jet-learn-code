import random

while True:
    print("Press 1 to view the orders. \n Press 2 to order. \n Press 3 to delete all orders. \n Press 4 to leave and save application. \n Press 5 to abruptly leave the application with a 50 percent chance for all data to be deleted.")
    try:
        user = int(input("Which would you like to do.          "))
        if user == 1:
            file = open("filee.txt","r")
            print("------------------------------------------------\n",file.read(),"\n------------------------------------------------")
        elif user==2:
            file = open("filee.txt","a")
            text = input("What would you like to order?           ")
            textq = input("How many?          ")
            file.write("\n" + text + " x" + textq)
        elif user == 3:
            backuptext = input("Are you sure you want to delete all orders?(y/n)           ")
            if backuptext == "y":
                print("DELETING.................")
                file = open("filee.txt","w")
                file.write("")
            elif backuptext=="n":
                print("STOPPING DELETE PROCESS.............")
            else:
                print("Invalid input")
        elif user == 4:
            break
        elif user == 5:
            r = random.randint(1,2)
            if r==1:
                break
            else:
                file=open("filee.txt","w")
                file.write("")
                break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    print("\n")