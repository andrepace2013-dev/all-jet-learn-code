def f_to_c(f):
    return (f - 32) * 5/9

def c_to_f(c):
    return c * 9/5 + 32

while True:
    print("**************************************************************")
    print(" Press 1 to convert Fahrenheit to Celsius. \n Press 2 to convert Celsius to Fahrenheit. \n Press 3 to exit.")
    print("**************************************************************")

    try:
        inpInt = int(input("Which tempreture do you want to convert.            "))
        if inpInt==1:
            fc=float(input("Enter the fahrenheit you want to be converted to celsuis.            "))
            print(format(fc, ".2f") + " degrees fahrenheit is equal to " + format(f_to_c(fc), ".2f") + " degrees celsius")
        elif inpInt==2:
            cf=float(input("Enter the celsuis you want to be converted to fahrenheit.            "))
            print(format(cf,".2f")+"degrees celsuis is equal to"+format(c_to_f(cf),".2f")+"degrees fahrenheit")
        elif inpInt==3:
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    print("\n")