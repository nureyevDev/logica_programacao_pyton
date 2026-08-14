def exibir_menu():
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Pesquisar livro")
    print("4 - Atualizar livro")
    print("5 - Registrar empréstimo")
    print("6 - Registrar devolução")
    print("7 - Remover livro")
    print("8 - Encerrar")

    return input("Escolha uma opção: ")

def buscar_por_codigo(livros, codigo):
    for livro in livros:
        if livro["codigo"] == codigo:
            return livro
    return None

def buscar_por_titulo(livros, titulo):
    for livro in livros:
        if livro["titulo"].lower() == titulo.lower():
            return livro
    return None

def cadastrar_livro(livros, codigo, titulo, autor, ano, categoria):
    if buscar_por_codigo(livros, codigo):
        return False

    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "ano": ano,
        "categoria": categoria,
        "disponivel": True
    }

    livros.append(livro)
    return True


def listar_livros(livros):
    if not livros:
        print("\nNenhum livro cadastrado.")
        return

    print("\n===== LIVROS CADASTRADOS =====")

    for livro in livros:
        status = "Disponível" if livro["disponivel"] else "Emprestado"

        print(f"Código: {livro['codigo']}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Categoria: {livro['categoria']}")
        print(f"Status: {status}")
        print("-" * 40)


def pesquisar_livro(livros):
    opcao = input("Digite '1' para pesquisar código ou '2' Titulo: ")

    if opcao == "1":
        codigo = input("Código: ")
        return buscar_por_codigo(livros, codigo)

    elif opcao == "2":
        titulo = input("Título: ")
        return buscar_por_titulo(livros, titulo)

    else:
        print("Opção inválida.")
        return None


def atualizar_livro(livro):
    print("\nDigite os novos dados:")

    livro["titulo"] = input("Título: ")
    livro["autor"] = input("Autor: ")
    livro["ano"] = int(input("Ano: "))
    livro["categoria"] = input("Categoria: ")


def registrar_emprestimo(livro):
    if not livro["disponivel"]:
        return False

    livro["disponivel"] = False
    return True


def registrar_devolucao(livro):
    if livro["disponivel"]:
        return False

    livro["disponivel"] = True
    return True


def remover_livro(livros, codigo):
    livro = buscar_por_codigo(livros, codigo)

    if livro:
        livros.remove(livro)
        return True

    return False


livros = []

while True:
    opcao = exibir_menu()

    if opcao == "1":
        codigo = input("Código: ")
        titulo = input("Título: ")
        autor = input("Autor: ")
        ano = int(input("Ano: "))
        categoria = input("Categoria: ")

        if cadastrar_livro(
            livros,
            codigo,
            titulo,
            autor,
            ano,
            categoria
        ):
            print("Livro cadastrado com sucesso!")
        else:
            print("Já existe um livro com esse código.")

    elif opcao == "2":
        listar_livros(livros)

    elif opcao == "3":
        livro = pesquisar_livro(livros)

        if livro:
            status = "Disponível" if livro["disponivel"] else "Emprestado"

            print("\n===== LIVRO ENCONTRADO =====")
            print(f"Código: {livro['codigo']}")
            print(f"Título: {livro['titulo']}")
            print(f"Autor: {livro['autor']}")
            print(f"Ano: {livro['ano']}")
            print(f"Categoria: {livro['categoria']}")
            print(f"Status: {status}")
        else:
            print("Livro não encontrado!")

    elif opcao == "4":
        codigo = input("Código do livro: ")
        livro = buscar_por_codigo(livros, codigo)

        if livro:
            atualizar_livro(livro)
            print("Livro atualizado com sucesso!")
        else:
            print("Livro não encontrado.")

    elif opcao == "5":
        codigo = input("Código do livro: ")
        livro = buscar_por_codigo(livros, codigo)

        if livro:
            if registrar_emprestimo(livro):
                print("Empréstimo registrado com sucesso!")
            else:
                print("Livro já está emprestado.")
        else:
            print("Livro não encontrado!")

    elif opcao == "6":
        codigo = input("Código do livro: ")
        livro = buscar_por_codigo(livros, codigo)

        if livro:
            if registrar_devolucao(livro):
                print("Devolução registrada com sucesso!")
            else:
                print("O livro já estava disponível.")
        else:
            print("Livro não encontrado!")

    elif opcao == "7":
        codigo = input("Código do livro a remover: ")

        if remover_livro(livros, codigo):
            print("Livro removido com sucesso!")
        else:
            print("Livro não encontrado!")

    elif opcao == "8":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida! Tente novamente.")