print("Welcome to the to do list application.")
todo=[]
while True:
    print("press 1 to add a new task.\n press 2 to update a task \n press 3 to remove a task \n press 4 to view all tasks \n press 5 to remove all")
    try:
        u=int(input("Enter your choice      "))
        print("-"*20)
        if u==1:
            n=input("What is the NEW task?     ")
            todo.append(n)
        elif u==2:
            n=input("What is the task that you want to update?     ")
            i=todo.index(n)
            a=input("Enter the updated task     ")
            todo[i]=a
        elif u==3:
            n=input("which task is complete?     ")
            todo.remove(n)
        elif u==4:
            if not todo:
                print("There are no current tasks.")
            else:
                print("These are the current tasks:")
                for i in todo:
                    print(i)
        elif u==5:
            todo.clear()
        else:
            print("invalid input, numbers only go up to 5")
    except ValueError:
        print("invalid input, enter numbers from 1-5 only.")
    print("-"*20)
    
    