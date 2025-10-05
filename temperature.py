temp = int(input("enter the tempreature"))
if temp<=20:
    print("cold")
elif temp<=35:
    print("normal")
else:
    print("hot")



calsius = int(input("Enter the temperature in celsius:"))
fahrenheit = (celsius * 9/5) + 32
print("The celsius degree in fahrenheit is:",fahrenheit)
