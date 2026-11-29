def k_to_p(kp):
    return kp*2.20462

def p_to_k(pk):
    return pk*0.453592

while True:
    print("**************************************************************")
    print(" Press 1 to convert kilograms to pounds. \n Press 2 to convert pounds to kilograms. \n Press 3 to exit.")
    print("**************************************************************")

    try:
        inpInt = int(input("Which weight do you want to convert.            "))
        if inpInt==1:
            kp=float(input("Enter the kilograms you want to be converted to pounds.            "))
            print(format(kp, ".2f") + " kilograms is equal to " + format(k_to_p(kp), ".2f") + " pounds")
        elif inpInt==2:
            pk=float(input("Enter the pounds you want to be converted to kilograms.            "))
            print(format(pk,".2f")+" pounds is equal to "+format(p_to_k(pk),".2f")+" kilograms")
        elif inpInt==3:
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    print("\n")