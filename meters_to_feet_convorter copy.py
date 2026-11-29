def k_to_p(kp):
    return kp*3.28084

def p_to_k(pk):
    return pk*0.3048

while True:
    print("**************************************************************")
    print(" Press 1 to convert meters to feet. \n Press 2 to convert feet to meters. \n Press 3 to exit.")
    print("**************************************************************")

    try:
        inpInt = int(input("Which weight do you want to convert.            "))
        if inpInt==1:
            kp=float(input("Enter the meters you want to be converted to feet.            "))
            print(format(kp, ".2f") + " meters is equal to " + format(k_to_p(kp), ".2f") + " feet")
        elif inpInt==2:
            pk=float(input("Enter the feet you want to be converted to meters.            "))
            print(format(pk,".2f")+" feet is equal to "+format(p_to_k(pk),".2f")+" meters")
        elif inpInt==3:
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    print("\n")