alunos = [
          "Ana",
          "Carlos",
          "Maria",
          "Pedro",
          "Lucas"
          ]

busca_aluno = input("Digite o nome do aluno que voçe procura: ")

for i, aluno in enumerate(alunos):
    if busca_aluno.lower() == aluno.lower():
        print(f"\nAluno encontrado na posição {i}!!!")
        break
if busca_aluno.lower() != aluno.lower():
        print("Aluno não encontrado!!!")

