alunos = []

aprovados = 0
recuperacao = 0
reprovados = 0

for i in range(5):
    print(f"Aluno {i+1} ")
    nome = input("Digite seu nome: ")
    media = float(input("Digite a media final: "))
   
    if media >= 7:
        resultado = "Aluno aprovado"
        aprovados +=1
    elif media >= 5:
        resultado = "Aluno de recuperação"
        recuperacao +=1
    else:
        resultado = "Aluno reprovado"
        reprovados +=1
        
    alunos.append([nome, media, resultado])


print("\n====LISTA DE ALUNOS====")
        
for aluno in alunos:
    print(f"Nome: {aluno[0]}")
    print(f"Média: {aluno[1]}")
    print(f"Resultado: {aluno[2]}\n")

print("=====BOLETIM FINAL=====")

print(f"Quantidade de aprovados: {aprovados}")
print(f"Quantidade em recuperação: {recuperacao}")
print(f"Quantidade de reprovados: {reprovados}")