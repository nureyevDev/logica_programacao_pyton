largura = float(input("Digite a largura da parede em metros: "))
altura = float(input("Digite a altura da parede em metros: "))
valor_m2 = float(input("Digite o valor cobrado por metro quadrado: "))

area = largura * altura
valor_total = area * valor_m2

print("\n--- Orçamento da Pintura ---")
print(f"Largura da parede: {largura:.2f} m")
print(f"Altura da parede: {altura:.2f} m")
print(f"Área da parede: {area:.2f} m²")
print(f"Valor por m²: R$ {valor_m2:.2f}")
print(f"Valor total do serviço: R$ {valor_total:.2f}")