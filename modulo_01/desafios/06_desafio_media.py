nome = input("Qual seu nome: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

print("\n========BOLETIM ESCOLAR========\n")
print(f"Nome: {nome}")
print(f"Primeira nota: {nota1:.2f}")
print(f"Segunda nota: {nota2:.2f}")
print(f"Terceira nota: {nota3:.2f}")
print(f"Quarta nota: {nota4:.2f}")
print(f"Media aritimética do semestre: {media:.2f}")