consulta_segura = {}

consulta_segura["Nome"] = input("Digite seu nome: ")
consulta_segura["Email"] = input("Digite seu e-mail: ")
consulta_segura["Cidade"] = input("Digite sua cidade: ")

print(consulta_segura)

chave = input("\nQual chave deseja consultar: ")
resultado_busca = consulta_segura.get(chave, "Chave não encontrada!")

print(f"{resultado_busca}")
