alunos = [
    "Ana",
    "Carlos",
    "Maria"
]

medias = [
    8.5,
    7.0,
    9.2
]

print("RELATÓRIO DE MÉDIAS\n")

for aluno, media in zip(alunos, medias):
    print(f"Aluno: {aluno} - Média: {media}")