dados_funcionario = {}

dados_funcionario["nome"] = input("Digite o nome do funconário: ")
dados_funcionario["cargo"] = input("Digite o cargo: ")
dados_funcionario["setor"] = input("Digite o setor do funcionário: ")
dados_funcionario["salario"] = float(input("Digite o salário do funcionário: "))

chave = input("\nDigite a chave que deseja remover: ")
remove_chave = dados_funcionario.pop(chave, "A chave não existe!")

print(remove_chave)
print(dados_funcionario)
    