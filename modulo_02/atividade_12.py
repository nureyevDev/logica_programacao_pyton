numero1 = int(input("Digite o primeiro numero: "))
numero2 = int(input("Digite o segundo numero: "))

igual = numero1 == numero2
diferente = numero1 != numero2
maior_que = numero1 > numero2
menor_que = numero1 < numero2
maior_ou_igual = numero1 >= numero2
menor_ou_igual = numero1 <= numero2

print(f"\nOs numeros são iguais? {igual}")
print(f"Os numeros são diferentes? {diferente}")
print(f"O primeiro é maior que o segundo? {maior_que}")
print(f"O primeiro é menor que o segundo? {menor_que}")
print(f"O primeiro é maior ou igual ao segundo? {maior_ou_igual}")
print(f"O primeiro é menor ou igual o segundo? {menor_ou_igual}")