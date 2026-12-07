num1=int(input("Enter the first number.         "))
num2=int(input("Enter the second number.          "))

def addition(num1,num2):
    if num1>num2:
        print(num1 ,"is bigger than", num2)
    if num1<num2:
            print(num2 ,"is bigger than", num1)
    else:
         print(num1 ,"is equal to", num2)

addition(num1,num2)