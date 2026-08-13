def calcular_media(nota1, nota2, nota3, nota4):
    return(nota1 + nota2 + nota3 + nota4) / 4

def situacao(resultado):
    if resultado >= 7:
        return 'Aprovado!'
    
    elif resultado >= 5:
        return 'Recuperação!'
    
    else:
        return 'Reprovado!'
    
def resultado_final(media, situacao):
    print(f'\nA média do aluno é: {media:.2f}')
    print(f'Situação do aluno: {situacao}')

nota1 = float(input("Digite a 1ª nota: "))
nota2 = float(input("Digite a 2ª nota: "))
nota3 = float(input("Digite a 3ª nota: "))
nota4 = float(input("Digite a 4ª nota: "))

media_aluno = calcular_media(nota1, nota2, nota3, nota4)
situacao_aluno = situacao(media_aluno)

resultado_final(media_aluno, situacao_aluno)