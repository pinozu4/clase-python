lado1 = int(input("Lado 1 en cm: "))
lado2 = int(input("Lado 2 en cm: "))
lado3 = int(input("Lado 3 en cm: "))

if lado1 == lado2 and lado1 == lado3:
    print(f"Tu triangulo es Equilatero : {lado1}cm, {lado2}cm, {lado3}cm.")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print(f"Tu triangulo es Isósceles : {lado1}cm, {lado2}cm, {lado3}cm.")
    if ((lado1**2 + lado2**2) == lado3**2) or ((lado2**2 + lado3**2) == lado1**2) or ((lado2**2 + lado3**2) == lado1**2):
        print("Tu triangulo es Rectangulo")
elif lado1 != lado2 and lado1 != lado3:
    print(f"Tu triangulo es Escaleno : {lado1}cm, {lado2}cm, {lado3}cm.")
    if ((lado1**2 + lado2**2) == lado3**2) or ((lado2**2 + lado3**2) == lado1**2) or ((lado2**2 + lado3**2) == lado1**2):
        print("Tu triangulo es Rectangulo")
else:
    print("Error...")