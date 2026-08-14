def exibir_menu():
    print("\n===== GERENCIAMENTO DE ESTOQUE =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Pesquisar produto")
    print("4 - Atualizar estoque")
    print("5 - Remover produto")
    print("0 - Encerrar")
    return input("Escolha uma opção: ")

def cadastrar_produto(estoque, nome, preco, quantidade):
    produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }
    estoque.append(produto)

def listar_produtos(estoque):
    if not estoque:
        print("\nNenhum produto cadastrado.")
        return

    print("\n=== PRODUTOS CADASTRADOS ===")
    for produto in estoque:
        print(f"Nome: {produto['nome']}")
        print(f"Preço: R$ {produto['preco']:.2f}")
        print(f"Quantidade: {produto['quantidade']}")
        print("-" * 30)


def pesquisar_produto(estoque, nome):
    for produto in estoque:
        if produto["nome"].lower() == nome.lower():
            return produto
    return None


def atualizar_estoque(produto, nova_quantidade):
    produto["quantidade"] = nova_quantidade


def remover_produto(estoque, nome):
    produto = pesquisar_produto(estoque, nome)

    if produto:
        estoque.remove(produto)
        return True

    return False


estoque = []

while True:
    opcao = exibir_menu()

    if opcao == "1":
        nome = input("Nome do produto: ")
        preco = float(input("Preço: R$ "))
        quantidade = int(input("Quantidade em estoque: "))

        cadastrar_produto(estoque, nome, preco, quantidade)
        print("Produto cadastrado com sucesso!")

    elif opcao == "2":
        listar_produtos(estoque)

    elif opcao == "3":
        nome = input("Digite o nome do produto: ")
        produto = pesquisar_produto(estoque, nome)

        if produto:
            print("\nProduto encontrado:")
            print(f"Nome: {produto['nome']}")
            print(f"Preço: R$ {produto['preco']:.2f}")
            print(f"Quantidade: {produto['quantidade']}")
        else:
            print("Produto não encontrado.")

    elif opcao == "4":
        nome = input("Nome do produto: ")
        produto = pesquisar_produto(estoque, nome)

        if produto:
            nova_quantidade = int(input("Nova quantidade: "))
            atualizar_estoque(produto, nova_quantidade)
            print("Estoque atualizado com sucesso!")
        else:
            print("Produto não encontrado.")

    elif opcao == "5":
        nome = input("Nome do produto a remover: ")

        if remover_produto(estoque, nome):
            print("Produto removido com sucesso!")
        else:
            print("Produto não encontrado.")

    elif opcao == "0":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")