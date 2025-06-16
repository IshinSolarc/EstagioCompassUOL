class Passaro:
    def voar(self):
        print('Voando...')
    
    def emitir_som(self):
        print('Som de passaro')

class Pato(Passaro):
    def emitir_som(self):
        print('Quack Quack')
        
class Pardal(Passaro):
    def emitir_som(self):
        print('Piu Piu')
        
print('Pato')
meu_pato = Pato()
meu_pato.voar()
meu_pato.emitir_som()

print('Pardal')
meu_pardal = Pardal()
meu_pardal.voar()
meu_pardal.emitir_som()
