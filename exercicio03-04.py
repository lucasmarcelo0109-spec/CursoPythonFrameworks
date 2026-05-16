# # 
# # Um exemplo bem legal usando o 'end'

# from time import sleep as pare
# from os import system as limp
# limp("cls")

# tempo = 0.5
# caractere = "█"

# print("Carregando arquivo no sistema. \nAguarde:")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere, end="")
# pare(tempo)
# print(caractere)

# print("Arquivo carregado com sucesso!!!")

import time
import os

def limp():
    os.system('cls' if os.name == 'nt' else 'clear')

limp()

total = 30 # O tamanho total da barra
print("Carregando arquivo no sistema:")

for i in range(total + 1):
    percentual = (i / total) * 100
    preenchido = '█' * i
    vazio = ' ' * (total - i)
    
    # \r move o cursor para o início da linha, sem pular para a próxima
    print(f'[{preenchido}{vazio}] {percentual:.2f}%', end='\r')
    time.sleep(0.1)

print("\nCarga completa!") # O \n garante que esta mensagem apareça em uma nova linha
