numero = int(input("Digite um número inteiro positivo: "))

soma = 0
contador = 1

while contador <= numero:
    soma += contador
    contador += 1

print(f"A soma é: {soma}")