num = int(input("Digita tu numero: "))

if num % 2 == 0 and num > 50:
    print(f"tu numero {num} es par y mayor a 50")
elif num % 2 == 0:
    print("Tu numero es par")
elif num % 2 != 0:
    print("Tu numero NO es par!!")
else:
    print("Error...")
