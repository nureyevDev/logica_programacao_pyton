numero_a = int(input("Digite o 1º número: "))
numero_b = int(input("Digite o 2º número: "))

def adicao(numero_a, numero_b):
    resultado = numero_a + numero_b
    return resultado

def subtracao(numero_a, numero_b):
    resultado = numero_a - numero_b
    return resultado

def multiplicacao(numero_a, numero_b):
    resultado = numero_a * numero_b
    return resultado

def divisao(numero_a, numero_b):
    resultado = numero_a / numero_b
    return resultado


print(f"\nA soma do primeiro número com o segundo é: {adicao(numero_a, numero_b)}")
print(f"A subtração do primeiro número com o segundo é: {subtracao(numero_a, numero_b)}")
print(f"A multiplicação do primeiro número com o segundo é: {multiplicacao(numero_a, numero_b)}")
print(f"A divisão do primeiro número com o segundo é: {divisao(numero_a, numero_b)}")
