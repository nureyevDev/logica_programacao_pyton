nome_usuario = input("Digite o nome do usuário: ")
salario_mensal = float(input("Digite o salario mensal: "))
despesa_moradia = float(input("Digite a despesa com moradia: "))
despesa_alimentacao = float(input("Digite a despesa com alimentação: "))
despesa_transporte = float(input("digite a despesa com transporte"))
outras_despesas = float(input("Digite suas outras despesas"))
#Variaveis nescessarias
total_despesas = salario_mensal - despesa_moradia - despesa_alimentacao - despesa_transporte - outras_despesas
saldo_restante = salario_mensal - despesa_moradia - despesa_alimentacao - despesa_transporte - outras_despesas 
percentual_comprometido = (salario_mensal * 100) / saldo_restante

print(f"Total das despesas: {despesa_moradia + despesa_alimentacao + despesa_transporte + outras_despesas}")
print(f"Saldo restante: {salario_mensal - despesa_moradia - despesa_alimentacao - despesa_transporte - outras_despesas}")


print("\nCOMPARAÇÕES")
print(f"O salário é maior que o total de despesas? {salario_mensal > total_despesas}")
print(f"O saldo restante é maior que zero? {saldo_restante >= 0}")
print(f"O percentual comprometido é maior ou igual a 80%? {percentual_comprometido >= 80}")
print(f"O usuário possui saldo positivo e comprometeu menos de 80% da renda? "
        f"{saldo_restante > 0} and {percentual_comprometido < 80}"
)