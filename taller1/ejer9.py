edad = int(input("Digita tu edad: "))
dia = input("Digita tu día: ").lower()

if (edad <= 11 or edad >= 66) or dia == "lunes":
    print(f"Tienes descuento!!")
else:
    print("NO tienes descuento")