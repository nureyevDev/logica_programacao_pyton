distancia = float(input("Digite a distancia percorrida em km: "))
quantidade_combustivel = float(input("Digite a quantidade de litros de combustivel consumidas: "))

consumo_medio = distancia / quantidade_combustivel

print("\n========RESUMO DA VIAGEM========\n")
print(f"Distancia percorrida: {distancia:.2f} km.")
print(f"Quantidade de combustivel consumida: {quantidade_combustivel:.2f} litros.")
print(f"Consumo médio: {consumo_medio:.2f} km.")