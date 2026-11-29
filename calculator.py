print("Welcome to the calculator!!!")
string="qwertyuiopasdfghjklzxcvbnm"
while True:
    try:
        sum=input("Tell me the equation.          ")
        for i in sum:
            if i in string:
                print("Enter numbers and symbols (*,/,+,-,()) ONLY")
                break
            else:
                print(eval(sum))
                break
    except ValueError:
        print("Invalid input")
    except ZeroDivisionError:
        for i in range(50):
            print("CAN NOT DIVIDE BY ZERO")
            raise Exception ("The number that gives is your weight.")
    print("\n")
   