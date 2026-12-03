nota1 = float(input("Digita tu nota #1: "))
nota2 = float(input("Digita tu nota #2: "))
nota3 = float(input("Digita tu nota #3: "))

resultado = (nota1 + nota2 + nota3) / 3

asis = int(input("Digita tu asistencia: "))

if resultado >= 3.0 and asis >= 80:
    print(f"Fuiste aprovado por tu buen rendimiento y buena asistencia!!")
elif resultado <= 2.9 and asis <= 79:
    print("Fuiste REPROVADO!!")
else:
    print("Error...")