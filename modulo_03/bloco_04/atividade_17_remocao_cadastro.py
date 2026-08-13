estudantes = []

print("--- CADASTRO DE ESTUDANTES ---")
for i in range(4):
    print(f"\nDados do {i+1}º estudante:")
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    curso = input("Curso: ")
    
    novo_estudante = {"nome": nome, "idade": idade, "curso": curso}
    estudantes.append(novo_estudante)

print("\n--- CADASTRO CONCLUÍDO COM SUCESSO ---")

busca = input("\nDigite o nome do estudante que deseja remover: ")

estudante_localizado = None


for aluno in estudantes:
    if aluno["nome"].lower() == busca.lower():
        estudante_localizado = aluno
        break

if estudante_localizado:
    print(f"\nEstudante localizado: {estudante_localizado['nome']} ({estudante_localizado['curso']})")
    
    confirmacao = input("Tem certeza que deseja remover este registro? (S/N): ")
    
    if confirmacao.upper() == "S":
        estudantes.remove(estudante_localizado)
        print("\nEstudante removido com sucesso!")
    else:
        print("\nOperação cancelada. O registro foi mantido.")
else:
    print(f"\nErro: O estudante '{busca}' não foi encontrado.")

print("\n--- LISTA DE ESTUDANTES RESTANTES ---")
if estudantes:
    for aluno in estudantes:
        print(f"Nome: {aluno['nome']} | Idade: {aluno['idade']} anos | Curso: {aluno['curso']}")
else:
    print("A lista de estudantes está vazia.")