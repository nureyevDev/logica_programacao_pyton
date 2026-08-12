cadastro_produtos = []

for i in range(2):
    nome = input(f"\nInforme o nome do {i+1}º produto: ")
    categoria = input("Informe a categoria do produto: ")
    preco = float(input("Informe o preço do produto: "))
    quantidade = int(input("Informe a quantidade em estoque: "))
    
    dados_produtos = {
        "nome": nome,
        "categoria": categoria,
        "preco": preco,
        "quantidade": quantidade
    }
    cadastro_produtos.append(dados_produtos)
    
for cadastro in cadastro_produtos:
    print(cadastro.items())