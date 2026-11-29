# Count the odd numbers between 1 and 100 using the for loop.
num=0
for i in range(1, 100):
    if i % 2 != 0:
        print(i)
        num+=1
print("\n")
print("In between 1 to 100 there is a total of")
print(num)
print("Odd numbers.")
