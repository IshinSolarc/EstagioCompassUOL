def maiores_que_media(conteudo:dict)->list:
    valores = list(conteudo.values())
    media = sum(valores) / len(valores)
    acima_da_media = [(chave, conteudo[chave]) for chave in conteudo if conteudo[chave] > media]
    final = sorted(acima_da_media, key= lambda produto: produto[1])
    return final
    