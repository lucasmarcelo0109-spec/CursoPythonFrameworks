from os import system as limptela
limptela("cls")



distancia = float(input("Distância da viagem (KM): "))
consumo_kml = float(input("Consumo do carro (KM/L): "))
preco_gasolina = float(input("Preço do litro da gasolina (R$): "))

litros_necessarios = distancia / consumo_kml
custo_total = litros_necessarios * preco_gasolina

print(f"O custo total da viagem será de R$ {custo_total:.2f}")

