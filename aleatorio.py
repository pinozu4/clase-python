# aleatorios o azar..

from random import randint

edad = randint(10, 30)
print(f"La edad es: {edad}")

dado1 = randint(1, 6)
dado2 = randint(1, 6)
print(f"Dad1: {dado1}, Dad2: {dado2}")
suma = dado1 + dado2
print(suma)

# aleatorio entre opciones dadas
from random import choice
opciones = ["aprendiz", "instructor", "Coodinador"]
rol = choice(opciones)
print(rol)

opciones = ["conectado", "error", "en_espera"]
conexion_mysql = choice(opciones)
print(conexion_mysql)

if conexion_mysql == "error" or conexion_mysql == "en_espera":
    print("Hubo un error de conexion")
else:
    pass

if not(conexion_mysql == "conectado"):
    print("2Hubo un error de conexion")