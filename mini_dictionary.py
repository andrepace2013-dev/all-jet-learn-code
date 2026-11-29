dic={}
while True:
    print ("Press 1 to add a new word and its meaning. \n Press 2 to update a words meaning. \n Press 3 to delete a word. \n Press 4 to know the meaning of a word. \n Press 5 to view all words. \n Press 6 to delete all words. \n Press 7 to exit.")
    choice=int(input("Select the number corresponding to the service you need.          "))
    if choice==1:
        word=input("Enter the new word.         ")
        meaning=input("Enter the new words meaning.         ")
        dic[word]=meaning
    elif choice==2:
        changeword=input("Enter the word you want to update the meaning of.         ")
        changemeaning=input("Enter the words meaning.         ")
        dic[changeword]=changemeaning
    elif choice==3:
        delword=input("Enter the word you want to delete.         ")
        del dic[delword]
    if choice==4:
        specword=input("Enter the word you want to know the meaning of.         ")
        print("Meaning:",dic[specword])
    elif choice==5:
        print(dic)
    elif choice==6:
        del dic
    elif choice==7:
        break
    else:
        print("Invalid input")