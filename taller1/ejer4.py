temperatura = int(input("Digita la temperatura: "))

if temperatura < 15:
    print("Frio")
elif temperatura >= 15 and temperatura <= 25:
    print("Templado")
elif temperatura > 25:
    print("Calor")
else:
    print("Error...")