edad = int(input("Digita tu edad: "))

if edad >= 0 and edad <= 12:
    print("Eres un Niño")
elif edad >= 13 and edad <= 17:
    print("Eres un Joven")
elif edad >= 18 and edad <= 64:
    print("Eres un Adulto")
elif edad >= 65 and edad <= 110:
    print("Adulto Mayor")
else:
    print("Error...")