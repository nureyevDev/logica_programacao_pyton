livros = {}

livros["titulo"] = input("Digite o titulo do livro: ")
livros["autor"] = input("Digite o autor do livro: ")
livros["ano"] = int(input("Digite o ano do livro: "))
livros["categoria"] = input("Digite a categoria do livro: ")


print("\n=== TODAS AS CHAVES ===")
for chaves in livros.keys():
    print(chaves)

print("\n=== TODOS OS VALORES ===")
for valor in livros.values():
    print(valor)

print("\n=== PARES DE VALORES ===")
for pares in livros.items():
    print(pares)

print("\n=== TODAS INFORMAÇÕES CADASTRADAS ===")
for chave, valor in livros.items():
    print(f"{chave}: {valor}")