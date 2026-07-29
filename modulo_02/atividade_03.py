nome = input("Digite seu nome: ")
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura * altura)

if imc >= 40:
    print("Obesidade grau III (GRAVE)!")
elif imc >= 35:
    print("Obesidade grau II")
elif imc >= 30:
    print("Obesidade grau I")
elif imc >= 25:
    print("Sobrepeso")
elif imc >= 18.5:
    print("Peso normal")
else:
    print("Baixo peso")
    
print("\n===== FIM DO PROGRAMA=====")