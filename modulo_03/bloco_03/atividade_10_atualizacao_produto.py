atualizacao_produto = {
    "Nome": "Gabinete",
    "Preço": 500,
    "Quantidade": 25,
    
}

print(f"{atualizacao_produto}\n")

atualizacao_produto["categoria"] = input('Adicione a categoria do produto: ')
atualizacao_produto["Preço"] = float(input('Atualize o preço do produto: '))
atualizacao_produto["Quantidade"] = int(input('Atualiza a quantidade em estoque: '))

print(atualizacao_produto)
