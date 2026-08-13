def atualizacao(lista, nome_produto, quantidade):
    for produto in lista:
        if produto['nome'] == nome_produto:
            produto['quantidade'] == quantidade
            return True
    else:
        return False
    
cadastro_produto = [
    {'nome': 'Gabinete', 'preco': 300, 'quantidade': 12},
    {'nome': 'Teclado', 'preco': 119.99, 'quantidade': 23},
    {'nome': 'Pendrive', 'preco': 39.99, 'quantidade': 100}
]

busca = input('Informe o nome do produto que deseja atualizar: ')
atualizar_quantidade = int(input('Informe a nova quantidade: '))
atualizado = atualizacao(cadastro_produto, busca, atualizar_quantidade)

print(atualizado)

if atualizacao:
    print('Atualizado com sucesso!\n ')
    print(f'Lista atualizada: {cadastro_produto}')
else:
    print('Produto nao encontrado!')