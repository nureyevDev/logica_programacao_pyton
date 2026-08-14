def criar_sala(linhas, colunas):
    return [["L" for _ in range(colunas)] for _ in range(linhas)]


def exibir_sala(sala):
    print("\n=== MAPA DA SALA ===")
    for linha in sala:
        print(" ".join(linha))
    print("\nL = Livre | R = Reservado")


def reservar_lugar(sala, linha, coluna):
    if sala[linha][coluna] == "L":
        sala[linha][coluna] = "R"
        return True
    return False


def cancelar_reserva(sala, linha, coluna):
    if sala[linha][coluna] == "R":
        sala[linha][coluna] = "L"
        return True
    return False


def contar_disponiveis(sala):
    quantidade = 0

    for linha in sala:
        for lugar in linha:
            if lugar == "L":
                quantidade += 1

    return quantidade


def exibir_menu():
    print("\n===== SISTEMA DE RESERVAS =====")
    print("1 - Visualizar sala")
    print("2 - Reservar lugar")
    print("3 - Cancelar reserva")
    print("4 - Lugares disponíveis")
    print("0 - Encerrar")

    return input("Escolha uma opção: ")


sala = criar_sala(5, 5) 

while True:
    opcao = exibir_menu()

    if opcao == "1":
        exibir_sala(sala)

    elif opcao == "2":
        linha = int(input("Linha: "))
        coluna = int(input("Coluna: "))

        if reservar_lugar(sala, linha, coluna):
            print("Reserva realizada com sucesso!")
        else:
            print("Lugar já está reservado.")

    elif opcao == "3":
        linha = int(input("Linha: "))
        coluna = int(input("Coluna: "))

        if cancelar_reserva(sala, linha, coluna):
            print("Reserva cancelada com sucesso!")
        else:
            print("O lugar já está livre.")

    elif opcao == "4":
        livres = contar_disponiveis(sala)
        print(f"Lugares disponíveis: {livres}")

    elif opcao == "0":
        print("Programa encerrado!")
        break

    else:
        print("Opção inválida!")