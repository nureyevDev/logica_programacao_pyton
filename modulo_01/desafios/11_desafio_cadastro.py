nome_produto = input("Digite o nome do produto: ")
categoria = input("Digite a categoria do produto: ")
preco_unitario = float(input("Digite o preço unitário: "))
quantidade_estoque = int(input("Digite a quantidade disponível em estoque: "))

valor_total_estoque = preco_unitario * quantidade_estoque

print("\n===== Ficha de Cadastro do Produto =====\n")
print(f"Produto: {nome_produto}")
print(f"Categoria: {categoria}")
print(f"Preço Unitário: R$ {preco_unitario:.2f}")
print(f"Quantidade em Estoque: {quantidade_estoque}")
print(f"Valor Total do Estoque: R$ {valor_total_estoque:.2f}")