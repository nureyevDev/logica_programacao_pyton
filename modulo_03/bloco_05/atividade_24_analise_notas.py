# Solicite ao usuário cinco notas e armazene-as em uma lista. Crie uma função que receba essa lista e retorne a maior nota, a menor nota e a média. Utilize desempacotamento para receber e apresentar os resultados.
def analise_notas(notas):
    menor = min(notas)
    maior = max(notas)
    media = sum(notas) / len(notas)
    return menor, maior, media

lista_notas = []
for i in range(5):
    nota = float(input(f'Digite a {i+1}ª nota: '))
    lista_notas.append(nota)
    
menor_nota, maior_nota, media_notas = analise_notas(lista_notas)

print('\n==== RELATORIO DE NOTAS ====')
print(f'A menor nota é: {menor_nota:.1f}')
print(f'A maior nota é: {maior_nota:.1f}')
print(f'A média é: {media_notas:.2f}')        

            
            
    