alunos = []

while True:
    nome = input("Digite o nome do aluno: ")

    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 3: "))

    media = (nota1 + nota2 + nota3) / 3

    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    alunos.append([nome, nota1, nota2, nota3, media, situacao])

    resposta = input("Deseja cadastrar outro aluno? : ").lower()
    if resposta != "sim":
        break

print("\n=== RELATÓRIO ===")

aprovados = 0
medias = []

for aluno in alunos:
    print(f"\nNome: {aluno[0]}")
    print(f"Notas: {aluno[1]}, {aluno[2]}, {aluno[3]}")
    print(f"Média: {aluno}")
    print(f"Situação: {aluno[5]}")

    medias.append(aluno[4])

    if aluno[5] == "Aprovado":
        aprovados += 1

print("\n=== ESTATÍSTICAS DA TURMA ===\n")
print("Total de alunos:", len(alunos))
print("Média geral:", sum(medias) / len(alunos))
print("Maior média:", max(medias))
print("Menor média:", min(medias))
print("Percentual de aprovados:", (aprovados / len(alunos)) * 100, "%")