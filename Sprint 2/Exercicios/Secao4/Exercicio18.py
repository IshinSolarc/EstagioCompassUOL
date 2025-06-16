class Ordenadora:
    def __init__(self, lista):
        self.listaBaguncada = lista
    
    def ordenacaoCrescente(self):
        lista_crescrente = self.listaBaguncada
        return sorted(lista_crescrente)
    
    def ordenacaoDecrescente(self):
        lista_decrescrente = self.listaBaguncada
        return sorted(lista_decrescrente, reverse = True)
        
crescente = Ordenadora([3,4,2,1,5])
decrescente = Ordenadora([3,4,2,1,5])

print(crescente.ordenacaoCrescente())
print(decrescente.ordenacaoDecrescente())
