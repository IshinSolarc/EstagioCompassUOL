def conta_vogais(texto:str)-> int:
    vogais = 'aeiou'
    apenasVogais = list(filter(lambda letra: letra.lower() in vogais, texto))
    return len(apenasVogais)
    