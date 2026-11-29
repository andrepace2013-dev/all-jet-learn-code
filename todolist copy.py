print("Welcome to the to do list application.")
bl = [ 
        'Harry potter', 
        'Dogman', 
        'No Matter How Much You Promise to Cook or Pay the Rent You Blew It Cauze Bill Bailey Ain’t Never Coming Home Again', 
        'hatboy' ]
bbl=[]
while True:
    print("press 1 to borrow a book.\n press 2 return a book \n press 3 to view avalible books \n press 4 to view all borrowed books")
    try:
        u = int(input("Enter your choice      "))
        print("-"*20)
        if u == 1:
            print(bl)
            n = input("What is the book name you are borrowing?     ")
            bl.remove(n)
            bbl.append(n)
        elif u == 2:
            n = input("which book has been returned?     ")
            bl.append(n)
        elif u == 3:
            if not bl:
                print("There are no current tasks.")
            else:
                print("These are the current tasks:")
                for i in bl:
                    print(i)
        elif u==4:
            if not bbl:
                print("There are no books.")
            else:
                print("These are the current books:")
                for i in bbl:
                    print(i)
        else:
            print("invalid input, numbers only go up to 5")
    except ValueError:
            print("invalid input, enter numbers from 1-5 only.")
            print("-"*20)