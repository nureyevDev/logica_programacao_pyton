nome_alunos = []
notas_alunos = []

for numero in range(10):
    aluno = input(f"Digite o nome do {numero + 1}º aluno: ")
    nome_alunos.append(aluno)
   
    nota = float(input(f"Digite a nota: "))
    notas_alunos.append(nota)
    
print("\n======= BOLETIM =======\n")
notas_alunos.sort()
print(f"Notas em ordem crescente: {notas_alunos}")
    
notas_alunos.sort(reverse=True)
print(f"Notas em ordem decrescente: {notas_alunos}")
    
maior = max(notas_alunos)
print(f"Maior nota entre os alunos: {maior} pontos")
    
menor = min(notas_alunos)
print(f"Menor nota entre os alunos: {menor}")

media = sum(notas_alunos) / len(notas_alunos)
print(f"Média da turma: {media}")