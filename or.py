"""Pide rol("Admin" o "user") y clave (usa .upper()).
Si es "Admin", solicita codigo de seguridad ("Sena2026") y edad (debe ser entre 18 y 60 años). Si es "user", pide si es horario nocturno (S/N) y si tiene pase (S/N) (solo ingresa si tiene pase or no es de noche).
Si no es ninguno, ¡Acceso denegado!"""

rol = input("Digite su rol (Admin o user): ").upper()
if rol == "Admin":
    Clave = input ("Ingrese el codigo de seguridad")
    edad = int (input("Ingrese su edad")