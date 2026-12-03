rol = input("Digita tu rol: ").upper()
clave = input("Digita tu clave: ")
token = input("Tienes token S/N: ").lower()

if rol == "ADMIN" and clave == "ClAvE123" and token == "s":
    print("Entraste Bienvenido!!")
elif rol == "USER" and clave == "sEcrETO" and token == "s":
    print("Entraste Bienvenido!!")
else:
    print("Error...")

