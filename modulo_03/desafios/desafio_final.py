def calcular_media(notas: list[float]) -> float:
    if len(notas) == 0:
        return 0.0

    return sum(notas) / len(notas)

def definir_situacao(media: float) -> str:
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

def cadastrar_aluno(
    turma: list,
    matricula: str,
    nome: str,
    idade: int
) -> bool:

    for aluno in turma:
        if aluno["matricula"] == matricula:
            return False

    novo_aluno = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "notas": [],
        "media": 0.0,
        "situacao": "Sem notas"
    }

    turma.append(novo_aluno)
    return True

def buscar_aluno(turma, matricula):
    for aluno in turma:
        if aluno["matricula"] == matricula:
            return aluno

    return None

def listar_alunos(turma):
    if not turma:
        print("\nNenhum aluno cadastrado.")
        return

    print("\n===== ALUNOS CADASTRADOS =====")

    for aluno in turma:
        print(f"Matrícula: {aluno['matricula']}")
        print(f"Nome: {aluno['nome']}")
        print(f"Idade: {aluno['idade']}")
        print(f"Notas: {aluno['notas']}")
        print(f"Média: {aluno['media']:.2f}")
        print(f"Situação: {aluno['situacao']}")
        print("-" * 40)


def registrar_notas(aluno):
    quantidade = int(input("Quantas notas deseja registrar? "))

    notas = []

    for i in range(quantidade):
        nota = float(input(f"Nota {i + 1}: "))
        notas.append(nota)

    aluno["notas"] = notas
    aluno["media"] = calcular_media(notas)
    aluno["situacao"] = definir_situacao(aluno["media"])


def atualizar_cadastro(aluno):
    aluno["nome"] = input("Novo nome: ")
    aluno["idade"] = int(input("Nova idade: "))


def remover_aluno(turma, matricula):
    aluno = buscar_aluno(turma, matricula)

    if aluno:
        turma.remove(aluno)
        return True

    return False

def exibir_resumo(turma):
    if not turma:
        print("\nNão há alunos cadastrados.")
        return

    medias = [aluno["media"] for aluno in turma]

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    for aluno in turma:
        if aluno["situacao"] == "Aprovado":
            aprovados += 1
        elif aluno["situacao"] == "Recuperação":
            recuperacao += 1
        elif aluno["situacao"] == "Reprovado":
            reprovados += 1

    print("\n===== RESUMO DA TURMA =====")
    print(f"Quantidade de estudantes: {len(turma)}")
    print(f"Maior média: {max(medias):.2f}")
    print(f"Menor média: {min(medias):.2f}")
    print(f"Média geral: {sum(medias) / len(medias):.2f}")
    print(f"Quantidade de aprovados: {aprovados}")
    print(f"Quantidade em recuperação: {recuperacao}")
    print(f"Quantidade de reprovados: {reprovados}")

def exibir_menu():
    print("\n===== GERENCIAMENTO DA TURMA =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Pesquisar aluno")
    print("4 - Registrar notas")
    print("5 - Atualizar cadastro")
    print("6 - Remover aluno")
    print("7 - Exibir resumo da turma")
    print("8 - Encerrar")

    return input("Escolha uma opção: ")


turma = []

while True:
    opcao = exibir_menu()

    if opcao == "1":
        matricula = input("Matrícula: ")
        nome = input("Nome: ")
        idade = int(input("Idade: "))

        if cadastrar_aluno(turma, matricula, nome, idade):
            print("Aluno cadastrado com sucesso!")
        else:
            print("Já existe um aluno com essa matrícula.")

    elif opcao == "2":
        listar_alunos(turma)

    elif opcao == "3":
        matricula = input("Digite a matrícula: ")

        aluno = buscar_aluno(turma, matricula)

        if aluno:
            print("\n===== ALUNO ENCONTRADO =====")
            print(f"Matrícula: {aluno['matricula']}")
            print(f"Nome: {aluno['nome']}")
            print(f"Idade: {aluno['idade']}")
            print(f"Notas: {aluno['notas']}")
            print(f"Média: {aluno['media']:.2f}")
            print(f"Situação: {aluno['situacao']}")
        else:
            print("Aluno não encontrado.")

    elif opcao == "4":
        matricula = input("Matrícula do aluno: ")

        aluno = buscar_aluno(turma, matricula)

        if aluno:
            registrar_notas(aluno)
            print("Notas registradas com sucesso!")
        else:
            print("Aluno não encontrado.")

    elif opcao == "5":
        matricula = input("Matrícula do aluno: ")

        aluno = buscar_aluno(turma, matricula)

        if aluno:
            atualizar_cadastro(aluno)
            print("Cadastro atualizado com sucesso!")
        else:
            print("Aluno não encontrado.")

    elif opcao == "6":
        matricula = input("Matrícula do aluno: ")

        if remover_aluno(turma, matricula):
            print("Aluno removido com sucesso!")
        else:
            print("Aluno não encontrado.")

    elif opcao == "7":
        exibir_resumo(turma)

    elif opcao == "8":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")