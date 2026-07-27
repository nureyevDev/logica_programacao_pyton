nome_cliente = input("\nDigite o nome do cliente: ")
nome_produto = input("Digite o nome do produto: ")
preco_unitario = float(input("Digite o preço unitário: "))
quantidade = int(input("Digite a quantidade: "))
percentual_desconto = float(input("Digite o percentual de desconto: "))

subtotal = preco_unitario * quantidade
desconto = subtotal * percentual_desconto / 100
total = subtotal - desconto

print("\n===================\nRESUMO DA COMPRA\n===================\n")
print(f"Cliente: {nome_cliente}")
print(f"Produto: {nome_produto}")
print(f"Preço Unitario: {preco_unitario}")
print(f"Subtotal: {subtotal}")
print(f"Desconto: {desconto}")
print(f"Total: {subtotal - desconto}")
print("\n===================")
