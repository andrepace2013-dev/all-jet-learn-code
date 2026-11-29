while True:
    try:
        print("Press 1 to find a file. \nPress 2 to exit.")
        user=int(input("Which do you want to choose?         "))
        if user==1:
            filename=input("What is the name of the file you are searching for?          ")
            file=open(filename,"r")
            print("******")
            print(file.read())
            print("******")
        elif user==2:
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    except FileNotFoundError:
        print("Not a valid file")
    print("\n")