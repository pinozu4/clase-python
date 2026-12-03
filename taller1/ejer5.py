user = input("Usuario: ").lower()
password = input("Contraseña: ")

if user == "admin" and password == "1234":
    print("Acceso consedido")
else:
    print("Acceso Denegado!!")