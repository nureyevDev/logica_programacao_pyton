nome = input("Digite o nome do funcionário: ")
salario_atual = float(input("Qual seu salario atual: "))
percentual_aumento = float(input("Qual o percentual de aumento: "))

valor_reajuste = salario_atual * (percentual_aumento / 100)
novo_salario = salario_atual + valor_reajuste

print("\n--- Dados do Funcionário ---")
print(f"Nome: {nome}")
print(f"Salário atual: R$ {salario_atual:.2f}")
print(f"Percentual de aumento: {percentual_aumento:.2f}%")
print(f"Valor do reajuste: R$ {valor_reajuste:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")