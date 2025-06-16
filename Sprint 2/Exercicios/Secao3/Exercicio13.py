import random

random_list = random.sample(range(500), 50)

random_list.sort()
tam = len(random_list)
meio = tam // 2
mediana = (random_list[meio-1] + random_list[meio]) / 2
media = sum(random_list) / tam
valor_minimo = min(random_list)
valor_maximo = max(random_list)

print(f'Media: {media}, Mediana: {mediana}, Mínimo: {valor_minimo}, Máximo: {valor_maximo}')
