alunos = []
medias = []

quantidade = int(input("Quantos alunos deseja cadastrar? "))

for i in range(quantidade):
    print(f"\nCadastro do {i + 1}º aluno")

    nome = input("Nome: ")

    notas = []
    for j in range(4):
        nota = float(input(f"Digite a {j + 1}ª nota: "))
        notas.append(nota)

    media = sum(notas) / 4
    medias.append(media)

    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    alunos.append([nome, media, situacao])

print("\n===== RELATÓRIO FINAL =====")

for aluno in alunos:
    print(f"Nome: {aluno[0]}")
    print(f"Média: {aluno}")
    print(f"Situação: {aluno[2]}")
    print("-" * 40)

maior_media = max(medias)
menor_media = min(medias)
media_geral = sum(medias) / len(medias)

print(f"Maior média da turma: {maior_media:.2f}")
print(f"Menor média da turma: {menor_media:.2f}")
print(f"Média geral da turma: {media_geral:.2f}")