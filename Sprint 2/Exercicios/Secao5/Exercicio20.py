with open('number.txt', 'r') as arquivo:
    numeros = list(map(int, arquivo))
    
maioresPares = sorted(list(filter(lambda num: num % 2 == 0, numeros)), reverse = True)[:5]

print(maioresPares)
print(sum(maioresPares))
