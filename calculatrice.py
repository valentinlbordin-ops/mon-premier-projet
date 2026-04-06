print("=== Calculatrice ===")
a = float(input("Premier nombre : "))
b = float(input("Deuxième nombre) : "))
operation = input("Opération (+, -, *, /) : ")

if operation == "+":
    print("Résultat : " + str(a + b))
elif operation == "-":
    print("Résultat : " + str(a - b))
elif operation == "*":
    print("Résultat : " + str(a * b))
elif operation == "/":
    if b == 0:
        print("Erreur : impossible de diviser par zéro !")
    else:
        print("Résultat : " + str(a / b))
else:
    print("Opération non reconnue ! ")
