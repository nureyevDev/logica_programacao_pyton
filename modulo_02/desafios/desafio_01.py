saldo_disponivel = float(input("Digite o valor do saldo disponivel: R$ "))
valor_saque = float(input("Informe o valor desejado para saque: R$ "))

novo_saldo = saldo_disponivel - valor_saque

print("\n======= CAIXA 24 HRS =======\n")

if valor_saque <= saldo_disponivel:
    print("Operação realizada com sucesso!")
    print(f"Novo saldo: R$ {novo_saldo:.2f}")
    
else:
    print("Saldo insuficiente!")
    
print("\n====== FIM DA OPERAÇÃO ======")

