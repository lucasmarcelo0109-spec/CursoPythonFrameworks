saque = int(input("Insira o valor para saque:R$ "))
saldo = 100000.00

if saque >0 and (saque % 10) == 0:
    print(f"Sacando o valor de R$ {saque},00")
else: 
    print("Saque indisponivel, verifique se o valor é multiplo de 10.")

    