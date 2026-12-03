# Condicionales
# and, or y not

"""
n1 = int(input("Num1: "))
n2 = int(input("Num2: "))
n3 = int(input("Num3: "))

if (n1 + n2) > 20 and (n3 > 3):
    print("Todo funciona")
else:
    print("Algo esta mal")
"""

#login 

user = input("Digite su usuario: ")
password = input("Digite su contraseña: ")
tipo = input("Digite su rol: Aprendiz | Instructor ").lower()

if tipo in {'aprendiz', 'instructor'}:
    print("Rol correcto")
else:
    print("Rol incorrecto")
    tipo = None

estado = input("Digite su estado: Activo | Inactivo ").lower()

if estado in {'activo', 'inactivo'}:
    print("Estado correcto")
else:
    print("Estado incorrecto")
    estado = None


if user == "admin" and password == "ADSO" and (tipo == "instructor") and (estado == "activo"):
    print("Bienvenido!!")
else:
    print("Usuario o contraseña incorrectos...")


# 0 y 3 : Deficiente, 3.1 y 4 : bueno, mayor que 4: excelente
nota = float(input("Digite su nota: "))

if nota >= 0 and nota <= 3:
    print("Deficiente")
elif nota > 3 and nota <= 4:
    print("Bueno")
elif nota > 4:
    print("Excelente")
else:
    print("Error....")


# 