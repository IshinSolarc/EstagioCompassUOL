class Estudante:
    def __init__(self, nome, notas):
        self.nome = nome
        self.notas = sorted(notas, reverse = True)
        
    def mediaTop3(self):
        return round(sum(self.notas[:3])/3 ,2)
        
    def imprimir(self):
        print(f'Nome: {self.nome} Notas: {self.notas[:3]} Média: {self.mediaTop3()}')

import csv

dados = []
estudantes = []

with open('estudantes.csv', 'r') as arquivo:
    leitorcsv = csv.reader(arquivo)
    for linha in leitorcsv:
        dados.append(linha)
        
dados.sort()

for dado in dados:
    estudantes.append(Estudante(dado[0], list(map(int, dado[1:]))))

for estudante in estudantes:
    estudante.imprimir()
