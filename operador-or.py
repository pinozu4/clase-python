# Preguntar el rol de un usuario
"""
Secretaria ó Coordinador: permiso de revisar boletines
Directo: Firmar boletines
Docente ó Estudiante: Revisar notas
"""

tipo = input(""" 
Que rol tiene?
    Secretaria
    Coordinador
    Director
    Docente
    Estudiante
    : """).lower()

if tipo == "secretaria" or tipo == "coordinador":
    print("Revisar boletin")
elif tipo == "director":
    print("Firmar boletines")
elif tipo == "docente" or tipo == "estudiante":
    print("Revisar notas")
else:
    print("No tiene permisos...")