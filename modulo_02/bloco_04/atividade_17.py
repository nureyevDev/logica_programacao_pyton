produtos = []

while True:
    nome = input("Digite o nome do produto ou (fim) para encerrar: ")
    
    if nome.lower() == "fim":
        break
    produtos.append(nome)

verificacao = input("\nVerifique se o produto desejado esta cadastrado: ")

if verificacao in produtos:
    posicao = produtos.index(verificacao)
    print(f"Produto cadastrado na posição: {posicao + 1}")
else:
    print("Produto não encontrado!")