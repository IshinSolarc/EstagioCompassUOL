lista = ['maça', 'arara', 'audio', 'radio', 'radar', 'moto']

for palavra in lista:
    print(f'A palavra: {palavra} ',end='')
    if palavra[::-1] == palavra:
        print('é um palíndromo')
    else:
        print('não é um palíndromo')
