texto = input("Digita tu texto: ")

if texto == texto.lower():
    print(f"Tu texto {texto} es total minuscula")
elif texto == texto.upper():
    print(f"Tu texto {texto} es total MAYUSCULA")
elif texto.upper() and texto.lower():
    print(f"Tu texto {texto} es mixto")
else:
    print("Error...")
    
