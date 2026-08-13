def pesquisa_produto(lista_produto, nome_produto):
    for produto in lista_produto:
        if produto['nome'] == nome_produto:
            return produto
        else:
            return None
        
produtos_cadastrados = [
    {'nome': 'Café', 'preco': 18.99, 'quantidade': 34},
    {'nome': 'Arroz', 'preco': 32.50, 'quantidade': 100},
    {'nome': 'Feijão', 'preco': '11.99', 'quantidade': 97}   
]

pesquisa = input('Informe o nome do produto que deseja pesquisar: ')
resultado_pesquisa = pesquisa_produto(produtos_cadastrados, pesquisa)

print(resultado_pesquisa)

