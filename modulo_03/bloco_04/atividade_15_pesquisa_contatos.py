
contatos = [
    {
        "nome": "Nureyev",
        "telefone": "(86) 99599-1451",
        "email": "nureyev@email.com"
    },
    {
        "nome": "Claudio",
        "telefone": "(86) 98868-3222",
        "email": "claudio@email.com"
    },
    {
        "nome": "Hudson",
        "telefone": "(86) 99977-3783",
        "email": "hudson@email.com"
    }
]


nome_procurado = input("Digite o nome do contato que deseja buscar: ")

encontrado = False

for contato in contatos:
    if contato["nome"].lower() == nome_procurado.lower():
        print("\nContato encontrado:")
        print(f"Nome: {contato['nome']}")
        print(f"Telefone: {contato['telefone']}")
        print(f"E-mail: {contato['email']}")
        encontrado = True
        break

if not encontrado:
    print("\nContato não encontrado.")