from os import system as limptela
limptela("cls")


frase = input("Insira uma frase: ").split()

palavras = [frase.capitalize() for frase in frase]
resultado = "".join(palavras)

print(resultado)