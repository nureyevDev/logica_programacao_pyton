valor_compra = float(input("Qual valor total da compra: "))
valor_cliente = float(input("Qual valor entregue pelo cliente: "))

troco = valor_cliente - valor_compra

print("\n========GRSTÃO DE TROCO========\n")
print(f"Total da compra: R$ {valor_compra:.2f}")
print(f"Valor entregue pelo cliente: R${valor_cliente:.2f}")
print(f"Valor do troco: R${troco:.2f}")