from os import system as limptela
limptela("cls")

base = int(input("Digite o número base: "))
expoente = int(input("Digite o expoente: "))

potencia = base ** expoente

print(f"{base} elevado a {expoente} é igual a {potencia}")