def func(lista):
    tam = len(lista)
    tam_parte = tam // 3
    lista1 = lista[:tam_parte]
    lista2 = lista[tam_parte:tam_parte*2]
    lista3 = lista[tam_parte*2:]
    
    return lista1, lista2, lista3
    
    
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
res1, res2, res3 = func(lista)
print(f'{res1} {res2} {res3}')
