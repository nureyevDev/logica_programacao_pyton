atualizacao_produto = {
    "nome": "Gabinete",
    "preço": 500,
    "quantidade": 25,
    
}

print(f"{atualizacao_produto}\n")

atualizacao_produto["categoria"] = input('Adicione a categoria do produto: ')
atualizacao_produto["preço"] = float(input('Atualize o preço do produto: '))
atualizacao_produto["quantidade"] = int(input('Atualiza a quantidade em estoque: '))

print(atualizacao_produto)
