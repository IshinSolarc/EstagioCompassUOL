from functools import reduce

def calcula_saldo(lancamentos) -> float:
    valores = map(lambda chave: chave[0] if chave[1] == 'C' else -chave[0], lancamentos)
    total = reduce(lambda total, valor: total + valor, valores)
    return total
