from os import system as limptela
limptela("cls")

numero1 = float(input("insira o primriro número: "))
numero2 = float(input("Insir o segundo número: "))

operação = input("Insira a operação que deseja ralizar(+,-,*,/): ")

if operação == "+":
    resultado = numero1 + numero2
    print(f"O resultado da operação {numero1} + {numero2} é {resultado}")

elif operação == "-":
    resultado = numero1 - numero2
    print(f"O resultado da operação {numero1} - {numero2} é {resultado}")

elif operação == "*":
     resultado = numero1 * numero2
     print(f"O resultado da operação {numero1} * {numero2}é {resultado}")

elif operação == "/": 
    if numero2 != 0:
       resultado = numero1 / numero2
       print(f"O resultado da operação {numero1} / {numero2} é {resultado}")

    else:
     print("Erro. Não é possivel dividir por zero!")

