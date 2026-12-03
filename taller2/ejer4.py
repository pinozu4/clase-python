ingre = int(input("Digite su ingreso: "))
depen = int(input("Digite la cantidad de dependientes: "))

if ingre < 1000:
    print("No pagas nada")
elif ingre >= 1000 and ingre <= 3000:
    if depen >= 2:
        ingre = (ingre * 7) / 100
        print("Como tienes 2 o mas dependientes solo pagas el 7%")
    else:
        ingre = (ingre * 10) / 100
        print("Debes pagar el 10%")
elif ingre >= 3000 and ingre <= 7000:
    if depen >= 2:
        print("Como tienes 2 o mas dependientes solo pagas el 12%")
    else:
        print("Debes pagar el 15%")
elif ingre >= 7000:
    if depen >= 2:
        print("Como tienes 2 o mas dependientes solo pagas el 18%")
    else:
        print("Debes pagar el 20%")
else:
     print("Error...")
     