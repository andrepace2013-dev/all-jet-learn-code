filename = "file.py"

while True:
    print("Press 1 to view the journal. \n Press 2 to write in the journal. \n Press 3 to delete a journal. \n Press 4 delete a line of code. \n Press 5 to end the program")
    try:
        user=int(input("What would you like to do?          "))
        if user == 1:
            file = open("file.py","r")
            print("------------------------------------------------\n",file.read(),"\n------------------------------------------------")
        elif user == 2:
            file = open("file.py","a")
            text = input("What would you like to write it your journal.           ")
            file.write("\n"+text)
        elif user == 3:
            backuptext = input("Are you sure you want to delete your text? (Y/N)           ")
            if backuptext.upper() == "Y":
                print("DELETING ALL TEXT.................")
                file = open("file.py","w")
                file.write("")
            elif backuptext.upper() == "N":
                print("STOPPING DELETE PROCESS.............")
            else:
                print("Invalid input")
        elif user==4:
            lineToDelete = int(input("Which line do you want to delete?            "))
            sure = input("Are you sure you want to delete this line? (Y/N)     ")
            if sure.upper() == "N":
                print("STOPPING DELETE PROCESS.............")
            elif sure.upper() == "Y":
                print("DELETING LINE " + str(lineToDelete) + ".........................")
                with open(filename, 'r') as file:
                    lines = file.readlines()
                    if len(lines) < lineToDelete:
                        print("LINE DOES NOT EXIST IN FILE .............")
                        print("STOPPING DELETE PROCESS.............")
                    else:
                        # Replace content of line to delete with empty line
                        lines[lineToDelete-1] = ""
                        # Write all lines back to the file
                        with open(filename, 'w') as file:
                            file.writelines(lines)
        elif user==5:
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    print("\n")