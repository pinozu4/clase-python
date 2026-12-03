temp = int(input("Digita la temperatura: "))
humedad = int(input("Digita la humeda: "))
viento = int(input("Digita la viento: "))

if temp > 40 or viento > 80:
    print("Peligro")
elif ((temp >= 30 and temp <= 40) and humedad < 30) or (viento >= 50 and viento <= 80):
    print("Alerta")
elif (temp >= 18 and temp <= 25) and (humedad >= 40 and humedad <= 60) and viento < 20:
    print("Ideal o Normal")
else:
    print("Error...")