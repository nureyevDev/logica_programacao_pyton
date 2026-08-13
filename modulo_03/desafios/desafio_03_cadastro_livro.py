cadastro_livro = {}

cadastro_livro["titulo"] = input("Digite o titulo do livro: ")
cadastro_livro["autor"] = input("Digite o autor: ")
cadastro_livro["ano"] = int(input("Digite o ano do livro: "))
cadastro_livro["paginas"] = int(input("Digite a quantidade de páginas: "))
cadastro_livro["disponibilidade"] = input("Informe se o livro esta 'disponivel' ou 'indisponivel': ")

print("\nDigite a opção desejada: ")
print("1 - Consultar informações do livro")
print("2 - Alterar valor")
print("3 - Adicionar informações")
print("4 - Remover informações")
print("5 - Visualizar todo o cadastro")
print("6 - Encerrar o programa")

while True:
    opcao = int(input("\nDigite a opção desejada: "))
    if opcao == 6:
        print("Programa encerrado com suceso!")
        break
    match opcao:
        case 1:
            informacao = input("\nQual informação deseja? - (titulo, autor, ano, paginas ou disponibilidade): ")
            resultado = cadastro_livro.get(informacao, "Informação não encontrada")
            print(resultado)
        
        case 2:
            alterar = input("\nQual valor deseja alterar? - (titulo, autor, ano, paginas ou disponibilidade): ")
            alteracao = input(f"Qual o novo valor de {alterar}: ")
            
            cadastro_livro.update({alterar: alteracao})
            
            print(cadastro_livro)
        
        case 3:
            chave = input("\nDigite a nova informação: ")
            valor = input("Digite o novo valor: ")
            cadastro_livro[chave] = valor
            
            print(cadastro_livro)
        
        case 4:
            remover = input("\nDigite o que deseja remover - (titulo, autor, ano, paginas ou disponibilidade): ")
            
            if remover in cadastro_livro:
                del cadastro_livro[remover]
                
        case 5: 
            for chave, valor in cadastro_livro.items():
                print(f"\n{chave}: {valor}")
        
        case _:
            print("\nOpção inválida!")
                      