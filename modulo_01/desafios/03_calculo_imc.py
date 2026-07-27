nome = input("Digite seu nome: ")
altura = float(input("Digite sua altura em metros: "))
peso = float(input("Digite o se peso em kilogramas: "))

imc = peso / (altura ** 2)

print(f"Nome: {nome}")
print(f"Altura: {altura:.2f} metros")
print(f"Peso: {peso:.2f} kg")
print(f"IMC: {imc:.2f}")