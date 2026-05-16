# CRIAR UM SISTEMA QUE SOLICITE AO USUÁRIO QUE INSIRA SEUS DADOS:
# NOME: 
# DIA DE NASCIMENTO: 
# MES DE NASCIMENTO (DEVE SER UM NÚMERO): 
# ANO DE NASCIMENTO: 

# IMPRIMIR A SEGUINTE INFORMAÇÃO APÓS O USUÁRIO INSERIR SEUS DADOS:

# Bem vindo <nome> ao SENAI!!!
# Sua data de nascimento é <dia>/<mes>/<ano>.

# Calcular a idade do usuário com base em seu ano de nascimento
# e informar que ele tem XX anos.

# OBS: o mes de nascimento deve ser apresentado em forma de texto, como
# Janeiro, Fevereiro... Dezembro.
from os import system as limptela
limptela("cls")

from datetime import datetime 


dados_do_usuario = input("Insira seus dados a seguir:-Enter- ")
nome = input("Nome:")
dia_de_nascimento = int(input("Dia de nascimento: "))
mes_de_nascimento = int(input("Mês de nascimento: "))
ano_de_nascimento = int(input("insira seu ano de nascimento: "))

print(f"Bem vindo ao SENAI {nome}")

idade = datetime.now().year - ano_de_nascimento

print(f"{nome} voê tem {idade} de idade")