curso = "Programação em Python"
desconto = None

print("=== RESULTADOS DAS VERIFICAÇÕES ===")

res1 = "Python" in curso
print(f'1. "Python" está presente em curso?')
print(f'Previsão: True  | Resultado: {res1}\n')

res2 = "Java" not in curso
print(f'2. "Java" não está presente em curso?')
print(f'Previsão: True  | Resultado: {res2}\n')

res3 = "programação" in curso
print(f'3. "programação" está presente em curso?')
print(f'Previsão: False | Resultado: {res3}\n')

res4 = desconto is None
print(f'4. desconto é None?')
print(f'Previsão: True  | Resultado: {res4}\n')

res5 = desconto is not None
print(f'5. desconto não é None?')
print(f'Previsão: False | Resultado: {res5}\n')