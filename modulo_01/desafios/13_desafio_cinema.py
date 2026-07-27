nome_cliente = input("Digite o nome do cliente: ")
quantidade_ingressos = int(input("Digite a quantidade de ingressos: "))
valor_ingresso = float(input("Digite o valor unitário do ingresso: "))

valor_total = quantidade_ingressos * valor_ingresso

print("\n==== Resumo da Compra ====")
print(f"Cliente: {nome_cliente}")
print(f"Quantidade de ingressos: {quantidade_ingressos}")
print(f"Valor unitário: R$ {valor_ingresso:.2f}")
print(f"Valor total da compra: R$ {valor_total:.2f}")