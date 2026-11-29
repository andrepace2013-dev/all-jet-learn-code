power=int(input("how much power did you use"))
if power<=100:
    rate=power*5
elif power<=200:
    rate=(100*5)+((power-100)*7)
else:
    rate=(100*5)+(100*7)+((power-200)*10)
print(rate)