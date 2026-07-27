nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
profissao = input("Digite sua profissão: ")

print("\n==== Mensagem Personalizada ====")
print(f"Olá, {nome}! Você tem {idade} anos e trabalha como {profissao}.")

print("\n==== Conteúdo das Variáveis ====")
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Profissão: {profissao}")

print("\n==== Tipos de Dados ====")
print(f"Tipo de nome: {type(nome)}")
print(f"Tipo de idade: {type(idade)}")
print(f"Tipo de profissão: {type(profissao)}")

print("\n==== Verificações ====")
print(f"Idade maior que zero? {idade > 0}")
print(f"Nome contém a letra 'a'? {'a' in nome.lower()}")