def exibir_menu():
    print("\n===== AGENDA DE CONTATOS =====")
    print("1 - Cadastrar contato")
    print("2 - Listar contatos")
    print("3 - Pesquisar contato")
    print("4 - Atualizar contato")
    print("5 - Remover contato")
    print("0 - Encerrar")
    return input("Escolha uma opção: ")


def cadastrar_contato(agenda, nome, telefone, email):
    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email
    }
    agenda.append(contato)

def listar_contatos(agenda):
    if not agenda:
        print("\nNenhum contato cadastrado.")
        return

    print("\n=== CONTATOS CADASTRADOS ===")
    for contato in agenda:
        print(f"Nome: {contato['nome']}")
        print(f"Telefone: {contato['telefone']}")
        print(f"E-mail: {contato['email']}")
        print("-" * 30)

def pesquisar_contato(agenda, nome):
    for contato in agenda:
        if contato["nome"].lower() == nome.lower():
            return contato
    return None

def atualizar_contato(contato, novo_telefone, novo_email):
    contato["telefone"] = novo_telefone
    contato["email"] = novo_email

def remover_contato(agenda, nome):
    contato = pesquisar_contato(agenda, nome)

    if contato:
        agenda.remove(contato)
        return True
    return False


agenda = []

while True:
    opcao = exibir_menu()

    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        email = input("E-mail: ")

        cadastrar_contato(agenda, nome, telefone, email)
        print("Contato cadastrado com sucesso!")

    elif opcao == "2":
        listar_contatos(agenda)

    elif opcao == "3":
        nome = input("Digite o nome do contato: ")
        contato = pesquisar_contato(agenda, nome)

        if contato:
            print("\nContato encontrado:")
            print(f"Nome: {contato['nome']}")
            print(f"Telefone: {contato['telefone']}")
            print(f"E-mail: {contato['email']}")
        else:
            print("Contato não encontrado.")

    elif opcao == "4":
        nome = input("Nome do contato a atualizar: ")
        contato = pesquisar_contato(agenda, nome)

        if contato:
            novo_telefone = input("Novo telefone: ")
            novo_email = input("Novo e-mail: ")
            atualizar_contato(contato, novo_telefone, novo_email)
            print("Contato atualizado com sucesso!")
        else:
            print("Contato não encontrado.")

    elif opcao == "5":
        nome = input("Nome do contato a remover: ")

        if remover_contato(agenda, nome):
            print("Contato removido com sucesso!")
        else:
            print("Contato não encontrado.")

    elif opcao == "0":
        print("Agenda encerrada.")
        break

    else:
        print("Opção inválida. Tente novamente.")