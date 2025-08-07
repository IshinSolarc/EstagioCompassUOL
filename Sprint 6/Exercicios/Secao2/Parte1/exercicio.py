import random
import numpy as np
import names
import time
import os

# Etapa 1
lista_numeros = np.random.randint(1, 1000, size=250).tolist()
lista_numeros.reverse()
print("Lista de números:", lista_numeros)

# Etapa 2
lista_animais = ['Cachorro', 'Gato', 'Pássaro', 'Peixe', 'Coelho', 
                 'Hamster', 'Tartaruga', 'Porquinho-da-índia', 'Lagarto', 'Serpente',
                 'Furão', 'Chinchila', 'Rato', 'Gerbil', 'Coelho-anão']

lista_animais.sort()
[print(animal) for animal in lista_animais]
with open('etapa2.txt', 'w') as file:
    [file.write(f"{animal}\n") for animal in lista_animais]
    
# Etapa 3

random.seed(40)

qtd_nomes_unicos = 39080

qtd_numeros_aleatorios = 10000000

aux = []

for i in range(0, qtd_nomes_unicos):
    aux.append(names.get_full_name())

    
print(f'Gerando {qtd_nomes_unicos} nomes aleatórios')

dados = []

for i in range(0, qtd_numeros_aleatorios):
    dados.append(random.choice(aux))
    
with open('nomes_aleatorios.txt', 'w') as file:
    [file.write(f"{nome}\n") for nome in dados]

