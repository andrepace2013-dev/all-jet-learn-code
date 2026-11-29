def f_to_c(f):
    return (f - 32) * 5/9
def c_to_f(c):
    return c * 9/5 + 32
def tb_to_ts(tbp):
    return tbp*3
def cups_to_grams(c,g):
    return c*g
def grams_to_cups(g,c):
    return g/c
def h_to_m(hm):
    return hm*60
def m_to_s(ms):
    return ms*60
def s_to_h(sh):
    return sh/3600
def k_to_p(kp):
    return kp*2.20462
def p_to_k(pk):
    return pk*0.453592
def m_to_f(mf):
    return mf*3.28084
def f_to_m(fm):
    return fm*0.3048

def runMainMenu():
    print("**************************************************************")
    print(" Press 1 to convert Fahrenheit to Celsius. \n Press 2 to convert Celsius to Fahrenheit. \n Press 3 to convert hours to minutes. \n Press 4 to convert minutes to seconds. \n Press 5 to convert seconds to hours. \n Press 6 to convert kilograms to pounds. \n Press 7 to convert pounds to kilograms. \n Press 8 to convert tablespoons to teaspoons. \n Press 9 to convert cups to grams. \n Press 10 to convert grams to cups. \n Press 11 to convert meters to feet. \n Press 12 to convert feet to meters.\n Press 13 to exit.")
    print("**************************************************************")
    try:
        inpInt = int(input("Which convorter do you want to use?            "))
        return inpInt
    except ValueError:
        print("Invalid input")

def runContinueConvertingDialog():
    try:
        while True:
            inpYN = input("\n Do you want to do another conversion? (Y/N)            ")
            if inpYN.upper()=="N" or inpYN.upper()=="Y":
                return inpYN
    except ValueError:
        print("Invalid input")

while True:
    try:
        inpInt = runMainMenu()
        if inpInt==1:
            print("\n**************************************************************")
            print("TEMPERATURE CALCULATOR - ")
            print("\n**************************************************************")
            
            fc=float(input("Enter the fahrenheit you want to be converted to celsuis.            "))
            print("\n**************************************************************")
            print(format(fc, ".2f") + " degrees fahrenheit is equal to " + format(f_to_c(fc), ".2f") + " degrees celsius")
            print("**************************************************************")
        elif inpInt==2:
            cf=float(input("Enter the celsuis you want to be converted to fahrenheit.            "))
            print(format(cf,".2f") +"degrees celsuis is equal to" + format(c_to_f(cf),".2f") + "degrees fahrenheit")
        elif inpInt==3:
            hm=int(input("How many hours do you need to be converted to minutes.            "))
            print(h_to_m(hm))
        elif inpInt==4:
            ms=int(input("How many minutes do you need to be converted to seconds.            "))
            print(m_to_s(ms))
        elif inpInt==5:
            sh=int(input("How many seconds do you need to be converted to hours.            "))
            print(s_to_h(sh))
        elif inpInt==6:
            kp=float(input("Enter the kilograms you want to be converted to pounds.            "))
            print(format(kp, ".2f") + " kilograms is equal to " + format(k_to_p(kp), ".2f") + " pounds")
        elif inpInt==7:
            pk=float(input("Enter the pounds you want to be converted to kilograms.            "))
            print(format(pk,".2f")+" pounds is equal to " + format(p_to_k(pk),".2f") + " kilograms")
        elif inpInt==8:
            tbp=int(input("How many tablespoons do you need to be converted.            "))
            print(tb_to_ts(tbp))
        elif inpInt==9:
            c=int(input("how many cups do you have?         "))
            g=int(input("How many grams per cup.            "))
            print(cups_to_grams(c,g))
        elif inpInt==10:
            g=int(input("How many grams do you have?            "))
            c=int(input("How grams per cup"))
            print(grams_to_cups(g,c))
        elif inpInt==11:
            kp=float(input("Enter the meters you want to be converted to feet.            "))
            print(format(kp, ".2f") + " meters is equal to " + format(k_to_p(kp), ".2f") + " feet")
        elif inpInt==12:
            pk=float(input("Enter the feet you want to be converted to meters.            "))
            print(format(pk,".2f")+" feet is equal to " + format(p_to_k(pk),".2f") + " meters")
        elif inpInt==13:
            break
        else:
            print("Invalid input")
    except ValueError:
        print("Invalid input")
    print("\n")
    if runContinueConvertingDialog().upper()=="N":
        break