#Você deve Utilizar a função enumerate().
primeirosNomes = ['Joao', 'Douglas', 'Lucas', 'José']
sobreNomes = ['Soares', 'Souza', 'Silveira', 'Pedreira']
idades = [19, 28, 25, 31]

for indice, primeirosNomes in enumerate(primeirosNomes):
    print(f'{indice} - {primeirosNomes} {sobreNomes[indice]} está com {idades[indice]} anos')
