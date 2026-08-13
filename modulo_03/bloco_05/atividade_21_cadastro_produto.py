def cadastrar_produto(nome, preco, estoque):
    produto = {
        "nome": nome,
        "preco": preco,
        "estoque": estoque
    }
    return produto

nome_produto = input('Informe o nome do produto: ')
preco_produto = float(input('Informe o preço do produto: '))
estoque_produto = int(input('Informe a quantidade em estoque: '))

produto_cadastrado = cadastrar_produto(nome_produto, preco_produto, estoque_produto)
print(produto_cadastrado)