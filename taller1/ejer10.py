num1 = int(input("Numero #1: "))
num2 = int(input("Numero #2: "))
num3 = int(input("Numero #3: "))

if num1 > num2 and num1 > num3:
    print(f"{num1} es Mayor")
elif num2 > num1 and num2 > num3:
    print(f"{num2} es Mayor")
elif num3 > num1 and num3 > num2:
    print(f"{num3} es Mayor")
else:
    print("Error...")