class Pessoa:
    __nome = ''
    
    def __init__(self, id):
        self.id = id
    
    def nome(self):
        return self.__nome
    
    def nome(self, valor):
        self.__nome
        
pessoa = Pessoa(0) 
pessoa.nome = 'Fulano De Tal'
print(pessoa.nome)
