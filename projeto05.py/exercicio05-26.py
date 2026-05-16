from os import system as limptela
limptela("cls")


salario_mensal = float(input("Insira seu salário: "))
valor_parcelas = float(input("Insira o valor das parcelas: "))
tempo_de_empresa = int(input("A quanto tempo está trabalhando na empresa?: "))


limite_parcelas = salario_mensal * 0.30
emprestimo = salario_mensal > 3000,00 
condicao_tempo_empresa = tempo_de_empresa >= 2 
condicao_prestacao = valor_parcelas <= limite_parcelas

aprovacao = limite_parcelas and condicao_tempo_empresa and condicao_prestacao

# aprovado = aprovacao == True
# recusado = aprovacao != True

print(f"\nLimite da prestação (30%): R$ {limite_parcelas:.2f}")
print(f"Emprestimo aprovado?\n{aprovacao}")
