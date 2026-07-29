quantidade = 0
total = 0

venda = float(input("Digite o valor da venda ou (0 para encerrar): "))

if venda != 0:
    maior = venda
    menor = venda

while venda != 0:

    quantidade += 1
    total += venda

    if venda > maior:
        maior = venda

    if venda < menor:
        menor = venda

    venda = float(input("Digite o valor da venda (0 para encerrar): "))

if quantidade > 0:
    media = total / quantidade

    print("\n==== Relatório de Vendas ====\n")
    print(f"Quantidade de vendas: {quantidade}")
    print(f"Valor total vendido: {total:.2f}")
    print(f"Valor médio das vendas: {media:.2f}")
    print(f"Maior venda: {maior}")
    print(f"Menor venda: {menor}")
else:
    print("Nenhuma venda foi registrada.")
