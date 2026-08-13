
produtos = [
    {"nome": "Notebook", "preco": 3500, "estoque": 10},
    {"nome": "Mouse Sem Fio", "preco": 89.90, "estoque": 45},
    {"nome": "Teclado Mecânico", "preco": 250, "estoque": 20}
]

busca = input("Digite o nome do produto para atualizar o estoque: ")

produto_localizado = None

for produto in produtos:
    if produto["nome"] == busca:
        produto_localizado = produto
        break


if produto_localizado:
    print(f"\nProduto localizado: {produto_localizado['nome']}")
    print(f"Estoque atual: {produto_localizado['estoque']} unidades")
    
    
    novo_estoque = int(input("Digite a nova quantidade em estoque: "))
    produto_localizado["estoque"] = novo_estoque
    print("\nEstoque atualizado com sucesso!")
else:
    print(f"\nErro: O produto '{busca}' não foi encontrado.")


print("\n=== LISTA DE PRODUTOS ATUALIZADA ===")
for prod in produtos:
    print(f"Produto: {produto['nome']} | Preço: R$ {produto['preco']:.2f} | Estoque: {produto['estoque']} un")