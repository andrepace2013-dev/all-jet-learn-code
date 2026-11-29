# Print the multiplication table of a given number using the for loop.

num=0
mt = int(input("Which multiplication table do you want to use?             "))
mtl = int(input("How many times do you want the table to go up to?             "))

for i in range(mtl):
    num=num+mt
    print(num)