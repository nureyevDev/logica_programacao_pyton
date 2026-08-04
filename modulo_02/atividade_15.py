produtos = []
estoque = []

for i in range(5):
    nome_produto = input(f"\nDigite o nome do {i + 1}º produto: ")
    quantidade_estoque = int(input(f"Digite a quantidade do {i + 1}º produto: "))

    produtos.append(nome_produto)
    estoque.append(quantidade_estoque)

print("\nProdutos com quantidade iferior ou igual a cinco: ")    
for i in range(len(produtos)):
    if estoque[i] <= 5:
        print(f"{produtos[i]}: {estoque[i]} unidades")