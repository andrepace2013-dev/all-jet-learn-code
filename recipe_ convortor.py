def tb_to_ts(tbp):
    return tbp*3
def cups_to_grams(c,g):
    return c*g
def grams_to_cups(g,c):
    return g/c
while True:
    print("Press 1 to convert tablespoons to teaspoons. \n Press 2 to convert cups to grams. \n Press 3 to convert grams to cups. \n Press 4 to exit.")
    inp=int(input("Which measurement do you want to convert.            "))
    if inp==1:
        tbp=int(input("How many tablespoons do you need to be converted.            "))
        print(tb_to_ts(tbp))
    elif inp==2:
        c=int(input("how many cups do you have?         "))
        g=int(input("How many grams per cup.            "))
        print(cups_to_grams(c,g))
    elif inp==3:
        g=int(input("How many grams do you have?            "))
        c=int(input("How grams per cup"))
        print(grams_to_cups(g,c))
    elif inp==4:
        break
    else:
        print("Invalid input")