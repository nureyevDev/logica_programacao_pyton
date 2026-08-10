vendas = []

for i in range(5):
    venda = float(input(f"Digite o valor da {i + 1}ª venda: "))
    
    vendas.append(venda)

print("\n========== RELATORIO DE VENDAS ==========\n")
print(f"Quantidade de vendas: {len(vendas)}")
print(f"O valor total vendio é de: R$ {sum(vendas)}")
print(f"O valor da maior venda é de: R$ {max(vendas)}")
print(f"O valor da menor venda é de: R$ {min(vendas)}")
print(f"O valor médio de vendas é de: {sum(vendas) / len(vendas):.2f}")
print(f"Valores das vendas em ordem crescente:{sorted(vendas)}")
    