usuario_correto = "admin"
senha_correta = "python123"

usuario = ""
senha = ""

while usuario != usuario_correto or senha != senha_correta:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario != usuario_correto or senha != senha_correta:
        print("Usuário ou senha incorretos. Tente novamente.\n")

print("Login realizado com sucesso!")