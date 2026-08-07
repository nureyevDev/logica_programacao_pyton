produtos = []

for nome in range(10):
    nome_produto = input(f"Digite nome do {nome + 1}º Produto: ")
    produtos.append(nome_produto)

print()
produtos.sort()
print("Nome do Produto: ")

for produto in produtos:
    print(produto)