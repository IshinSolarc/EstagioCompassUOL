class Aviao:
    def __init__(self, modelo, velocidade_maxima, capacidade):
        self.modelo = modelo
        self.velocidade_maxima = velocidade_maxima
        self.capacidade = capacidade
        self.cor = 'Azul'

Aviao1 = Aviao('BOEING456', 1500, 400)
Aviao2 = Aviao('Embraer Praetor 600', 863, 14)
Aviao3 = Aviao('Antonov An-2', 258, 12)

lista_avioes = [Aviao1, Aviao2, Aviao3]

for aviao in lista_avioes:
    print(f'O avião de modelo{aviao.modelo} possui uma velocidade máxima de {aviao.velocidade_maxima}, capacidade para {aviao.capacidade} passageiros e é da cor {aviao.cor}.')
        