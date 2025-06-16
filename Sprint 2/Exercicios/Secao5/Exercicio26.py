def pares_ate(n:int):
    for valor in range(2, n+1, 2):
        yield valor
