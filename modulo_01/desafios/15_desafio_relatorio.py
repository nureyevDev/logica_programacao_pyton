vendedor = input("Digite o nome do vendedor: ")
cliente = input("Digite o nome do cliente: ")
produto = input("Digite o nome do produto: ")

quantidade = int(input("Digite a quantidade vendida: "))
preco_unitario = float(input("Digite o preço unitário: R$ "))
percentual_desconto = float(input("Digite o percentual de desconto (%): "))

subtotal = quantidade * preco_unitario
valor_desconto = subtotal * (percentual_desconto / 100)
total_venda = subtotal - valor_desconto

print("\n" + "=" * 40)
print("      RESUMO DA VENDA")
print("=" * 40)

print(f"Vendedor: {vendedor}")
print(f"Cliente: {cliente}")
print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço Unitário: R$ {preco_unitario:.2f}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {valor_desconto:.2f}")
print(f"Total da Venda: R$ {total_venda:.2f}")

print("\n==== Verificações com Operadores ====\n")

print(f"Quantidade maior que zero? {quantidade > 0}")

print(f"Valor final ultrapassa R$ 500,00? {total_venda > 500}")

print(f"Cliente contém a letra 'a'? {'a' in cliente.lower()}")

print(f"Variável desconto é diferente de None? {valor_desconto is not None}")

print(f"Quantidade válida e valor acima de R$ 500,00? " f"{(quantidade > 0) and (total_venda > 500)}")