def calcular_media(notas):
    return sum(notas) / len(notas)


def classificar_situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

def cadastrar_estudante(estudantes, nome, idade, notas):
    media = calcular_media(notas)
    situacao = classificar_situacao(media)

    estudante = {
        "nome": nome,
        "idade": idade,
        "notas": notas,
        "media": media,
        "situacao": situacao
    }

    estudantes.append(estudante)


def listar_estudantes(estudantes):
    if not estudantes:
        print("\nNenhum estudante cadastrado.")
        return

    print("\n=== LISTA DE ESTUDANTES ===")
    for estudante in estudantes:
        print(f"Nome: {estudante['nome']}")
        print(f"Idade: {estudante['idade']}")
        print(f"Notas: {estudante['notas']}")
        print(f"Média: {estudante['media']:.2f}")
        print(f"Situação: {estudante['situacao']}")
        print("-" * 30)

def pesquisar_estudante(estudantes, nome):
    for estudante in estudantes:
        if estudante["nome"].lower() == nome.lower():
            return estudante
    return None

def exibir_menu():
    print("\n===== SISTEMA DE ESTUDANTES =====")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Pesquisar estudante")
    print("0 - Encerrar")
    return input("Escolha uma opção: ")


estudantes = []

while True:
    opcao = exibir_menu()

    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))

        notas = []
        for i in range(1, 4):
            nota = float(input(f"Digite a {i}ª nota: "))
            notas.append(nota)

        cadastrar_estudante(estudantes, nome, idade, notas)
        print("Estudante cadastrado com sucesso!")

    elif opcao == "2":
        listar_estudantes(estudantes)

    elif opcao == "3":
        nome = input("Digite o nome do estudante: ")
        estudante = pesquisar_estudante(estudantes, nome)

        if estudante:
            print("\n=== ESTUDANTE ENCONTRADO ===")
            print(f"Nome: {estudante['nome']}")
            print(f"Idade: {estudante['idade']}")
            print(f"Notas: {estudante['notas']}")
            print(f"Média: {estudante['media']:.2f}")
            print(f"Situação: {estudante['situacao']}")
        else:
            print("Estudante não encontrado.")

    elif opcao == "0":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida!")