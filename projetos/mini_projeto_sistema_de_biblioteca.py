livros = []

while True:
    
    print()
    
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Pesquisar livro")
    print("4 - Remover livro")
    print("5 - Encerrar\n")
    
    opcao = input("Digite o numero da opção desejada: ")
    
    match opcao:
        
        case "1":
            cadastrar = input("\nDigite o nome do livro: ")
            livros.append(cadastrar)
            
        case "2":
            listar = print(f"Lista de livros cadastrados: {livros} ")       
        
        case "3":
            if not livros:
                print("Livro não encontrado!")
            else:
                pesquisa = input("Digite o livro que deseja encontrar: ")
                if pesquisa in livros:
                    print(f"{pesquisa} foi encontrado!")
                else:
                    print(f"{pesquisa} não está na lista!")
        
        case "4":
            if not livros:
                print("Nada para remover da lista!")
            else:
                remover = input("Digite o livro que deseja remover: ")
                if remover in livros:
                    livros.remove(remover)
                    print("Livro removido com sucesso!")
        case "5":
            break
        
        case _:
            print("Opção inválida!")