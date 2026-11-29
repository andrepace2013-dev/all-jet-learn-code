number=int(input("Enter a random number"))
if number%2==0:
    print("Even")
else:
    print("odd")

year=int(input("Enter a year"))
if year%4==0:
    print("This year is a leap year")
else:
    print("This year is not a leap year")

for i in range(1,11):
    table5=5*i
    print(table5)