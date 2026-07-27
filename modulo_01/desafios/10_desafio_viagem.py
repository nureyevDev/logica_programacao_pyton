distancia = float(input("Digite a distância total da viagem em kilometros: "))
consumo_medio = float(input("Digite o consumo médio do veículo km/l: "))
preco_combustivel = float(input("Digite o preço do litro do combustível: R$ "))

litros_necessarios = distancia / consumo_medio
custo_viagem = litros_necessarios * preco_combustivel

print("\n====== Gastos da Viagem ======")
print(f"Distância total: {distancia:.2f} km")
print(f"Consumo médio do veículo: {consumo_medio:.2f} km/l")
print(f"Preço do combustível: R$ {preco_combustivel:.2f}")
print(f"Litros necessários: {litros_necessarios:.2f} litros")
print(f"Custo estimado da viagem: R$ {custo_viagem:.2f}")