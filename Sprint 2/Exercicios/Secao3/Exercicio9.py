class Lampada:
    def __init__(self, booleano):
        self.ligada = booleano
        
    def liga(self):
        self.ligada = True
        
    def desliga(self):
        self.ligada = False
        
    def esta_ligada(self):
        return self.ligada

lamp = Lampada(True)
lamp.liga()
print(f'A lâmpada está ligada? {lamp.esta_ligada()}')
lamp.desliga()
print(f'A lâmpada está ligada? {lamp.esta_ligada()}')
