word=input("Type something.         ")

reverse = word[::-1]

print(reverse)

if word==reverse:
    print("The word has not changed ITS A PALINDROME.")
else:
    print("The word has changed.")