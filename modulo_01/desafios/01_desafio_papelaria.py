nome_produto = input("Digite o nome do produto: ")
preco_unitario = float(input("Digite o preço unitário: "))
quantidade_comprada = int(input("Digite a quantidade comprada: "))
percentual_desconto = float(input("Digite o percentual de desconto: "))

subtotal = preco_unitario * quantidade_comprada
valor_desconto = subtotal * (percentual_desconto / 100)
valor_final = subtotal - valor_desconto

print("\n=========RESUMO DA COMPRA=========\n")

print(f"Produto: {nome_produto}")
print(f"Preço unitário: R$ {preco_unitario:.2f}")
print(f"Quantidade: {quantidade_comprada}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {valor_desconto:.2f}")
print(f"Total a pagar: R${valor_final:.2f}\n")