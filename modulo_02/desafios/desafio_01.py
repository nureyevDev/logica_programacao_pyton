nome_usuario = input("Digite o nome do usuário: ")
salario_mensal = float(input("Digite o salario mensal: "))
despesa_moradia = float(input("Digite a despesa com moradia: "))
despesa_alimentacao = float(input("Digite a despesa com alimentação: "))
despesa_transporte = float(input("digite a despesa com transporte"))
outras_despesas = float(input("Digite suas outras despesas"))

print(f"Total das despesas: {despesa_moradia + despesa_alimentacao + despesa_transporte + outras_despesas}")
print(f"Saldo restante: {salario_mensal - despesa_moradia - despesa_alimentacao - despesa_transporte - outras_despesas}")

print("\nCOMPARAÇÕES")
print(f"O salário é maior que o total de despesas? {salario_mensal > }")