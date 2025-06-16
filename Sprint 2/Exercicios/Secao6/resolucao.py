import re

class BancoDeAtores:
    atores = []
    def __init__(self, atores):
        self.atores = atores
    
    def autorMaiorNumeroFilmes(self):
        if not self.atores:
            return None
        maior = max(self.atores, key=lambda ator: ator[2])
        return maior
    
    def mediaGross(self):
        if not self.atores:
            return 0
        total = sum(float(ator[5]) for ator in self.atores)
        return total / len(self.atores)
    
    def maiorAveragePerMovie(self):
        if not self.atores:
            return None
        maior = max(self.atores, key=lambda ator: float(ator[3]))
        return maior
    
    def filmesECitacoes(self):
        filmes = set(ator[4] for ator in self.atores)
        citacoesFilmes = [ator[4] for ator in self.atores]
        filme_e_num_citacoes = {}
        for filme in filmes:
            filme_e_num_citacoes[filme] = citacoesFilmes.count(filme)
        ordenado = sorted(filme_e_num_citacoes.items(), key=lambda ator: ator[1], reverse=True)
        return ordenado
    
    def decrescenteTotalGross(self):
        return sorted(self.atores, key=lambda ator: float(ator[1]), reverse=True)

with open('actors.csv', 'r') as arquivo:
    arquivo.readline()
    dados = arquivo.readlines()

atores = []

for dado in dados:
    matches = re.findall(r'"([^"]*)"|([^,]+)', dado)
    campos = []
    for grupo1, grupo2 in matches:
        valor = grupo1 if grupo1 else grupo2
        campos.append(valor.strip())
    atores.append(campos)
   
Banco = BancoDeAtores(atores)

with open('etapa-1.txt', 'w') as arquivo:
    maiorNumeroFilmes = Banco.autorMaiorNumeroFilmes()
    arquivo.write(f'{maiorNumeroFilmes[0]} - {maiorNumeroFilmes[2]}')

with open('etapa-2.txt', 'w') as arquivo:
    mediaGross = Banco.mediaGross()
    arquivo.write(f'{round(mediaGross, 2)}')

with open('etapa-3.txt', 'w') as arquivo:
    maiorAverage = Banco.maiorAveragePerMovie()
    arquivo.write(f'{maiorAverage[0]} - {round(float(maiorAverage[3]), 2)}')

with open('etapa-4.txt', 'w') as arquivo:
    filmes = Banco.filmesECitacoes()
    sequencia = 0
    for filme, num_citacoes in filmes:
        sequencia += 1
        arquivo.write(f'{sequencia} - {filme} - {num_citacoes}\n')

with open('etapa-5.txt', 'w') as arquivo:
    atoresDecrescente = Banco.decrescenteTotalGross()
    for ator in atoresDecrescente:
        arquivo.write(f'{ator[0]} - {ator[1]}\n')