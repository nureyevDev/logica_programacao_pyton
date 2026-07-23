nome_produto = (input("Qual o nome do produto? "))
preco_unitario = float(input("Qual o preço unitário? "))
quantidade = int(input("Qual a quantidade do produto? "))
percentual_desconto = float(input("Qual percentual de desconto (%)? "))

subtotal = preco_unitario * quantidade
valor_desconto = subtotal * percentual_desconto / 100 
total = subtotal - valor_desconto

quantidade_maior_zero = quantidade > 0
total_maior_100 = total > 100
contem_letra_a = "a" in nome_produto
desconto_diferente_none = percentual_desconto is not None

print("\n--- Resumo da Compra ---")
print(f"Produto: {nome_produto}")
print(f"Subtotal: R$ {subtotal}")
print(f"Valor do desconto: R$ {valor_desconto}")
print(f"Total da compra: R$ {total}")

print("\n--- Verificações ---")
print(f"Quantidade maior que zero? {quantidade_maior_zero}")
print(f"Total maior que R$ 100,00? {total_maior_100}")
print(f"Nome do produto contém a letra 'a'? {contem_letra_a}")
print(f"Desconto é diferente de None? {desconto_diferente_none}")


print(f"Quantidade maior que zero E total maior que R$ 100,00? "f"{quantidade_maior_zero and total_maior_100}")