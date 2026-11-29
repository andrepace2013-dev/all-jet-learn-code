def h_to_m(hm):
    return hm*60
def m_to_s(ms):
    return ms*60
def s_to_h(sh):
    return sh/3600
while True:
    print("Press 1 to convert hours to minutes. \n Press 2 to convert minutes to seconds. \n Press 3 to convert seconds to hours. \n Press 4 to exit.")
    inp=int(input("Which measurement do you want to convert.            "))
    if inp==1:
        hm=int(input("How many hours do you need to be converted to minutes.            "))
        print(h_to_m(hm))
    elif inp==2:
        ms=int(input("How many minutes do you need to be converted to seconds.            "))
        print(m_to_s(ms))
    elif inp==3:
        sh=int(input("How many seconds do you need to be converted to hours.            "))
        print(s_to_h(sh))
    elif inp==4:
        break
    else:
        print("Invalid input")