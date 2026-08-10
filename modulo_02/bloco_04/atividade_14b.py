nomes = []

for i in range(10):
    nome = input(f"Digite o {i+1}º nome: ")
    nomes.append(nome)

nomes.sort()
print("\nNomes em ordem alfabética:")
for nome in nomes:
    print(nome)

nomes.reverse()
print("\nNomes em ordem inversa:")
for nome in nomes:
    print(nome)

print(f"\nQuantidade de alunos cadastrados: {len(nomes)}")