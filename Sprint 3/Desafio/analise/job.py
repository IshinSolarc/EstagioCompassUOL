import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('/volume/csv_limpo.csv')

with open('/volume/respostas.txt', 'w') as f:
    # Q1- Qual é a artista que mais aparece nessa lista e possui a maior média de seu faturamento bruto (Actual gross)?
    artista_mais_faturamento = df.groupby('Artist')['Actual gross'].mean().idxmax()
    media_faturamento = df.groupby('Artist')['Actual gross'].mean().max()
    f.write("Q1:\n\n")
    f.write(f"--- Artista com maior média de faturamento: {artista_mais_faturamento} (${media_faturamento:,.2f})\n")

    # Q2- Das turnês que aconteceram dentro de um ano, qual a turnê com a maior média de faturamento bruto (Average gross)?
    turne_ano_unico = df[df['Start year'] == df['End Year']]
    turne_maior_media = turne_ano_unico.groupby('Tour title')['Average gross'].mean().idxmax()
    media_turne_maior = turne_ano_unico.groupby('Tour title')['Average gross'].mean().max()
    f.write("Q2:\n\n")
    f.write(f"--- Turnê com maior média de faturamento bruto em um único ano: {turne_maior_media} (${media_turne_maior:,.2f})\n")

    # Q3- Qual é a artista que mais aparece nessa lista e possui a maior média de seu faturamento bruto (Actual gross) em turnês que aconteceram dentro de um ano?
    artista_ano_unico = turne_ano_unico.groupby('Artist')['Actual gross'].mean().idxmax()
    media_faturamento_ano_unico = turne_ano_unico.groupby('Artist')['Actual gross'].mean().max()
    f.write("Q3:\n\n")
    f.write(f"--- Artista com maior média de faturamento em turnês de um único ano: {artista_ano_unico} (${media_faturamento_ano_unico:,.2f})\n")

# Q4 Para a artista que mais aparece nessa lista e que tenha o maior somatório de faturamento bruto, crie um gráfico de linhas que mostra o faturamento por ano da turnê (use a coluna Start Year). Apenas os anos com turnês.
artista_maior_faturamento = df.groupby('Artist')['Actual gross'].sum().idxmax()
faturamento_por_ano = df[df['Artist'] == artista_maior_faturamento].groupby('Start year')['Actual gross'].sum()
plt.plot(faturamento_por_ano.index, faturamento_por_ano.values, marker='o')
plt.title(f"Faturamento por ano da turnê de {artista_maior_faturamento}")
plt.xlabel('Ano')
plt.ylabel('Faturamento Bruto (Actual gross)')
plt.savefig('/volume/Q4.png')

# Q5- Q5 - Faça um gráfico de colunas demonstrando as 5 artistas com mais shows na lista.
top_artistas = df.groupby('Artist')['Shows'].sum().nlargest(5)
top_artistas.plot(kind='bar', color='skyblue')
plt.ylim(0, top_artistas.max() * 1.1)
plt.title('Top 5 Artistas com Mais Shows')
plt.xlabel('Artista')
plt.xticks(rotation=0)
plt.ylabel('Numero de Shows')
plt.savefig('/volume/Q5.png')
