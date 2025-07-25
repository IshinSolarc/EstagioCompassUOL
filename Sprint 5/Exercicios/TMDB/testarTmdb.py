import requests
import pandas as pd
from IPython.display import display
import os

api_key = os.getenv('TMDB_API_KEY')
url = f'https://api.themoviedb.org/3/movie/top_rated?api_key={api_key}&amp;language=pt-BR'

response = requests.get(url)
data = response.json()
filmes = []

for filme in data['results']:
    df = {'Título': filme['title'],
          'Data de Lançamento': filme['release_date'],
          'Visão Geral': filme['overview'],
          'Voto': filme['vote_count'],
          'Média de Votos': filme['vote_average'],}
    filmes.append(df)

df_filmes = pd.DataFrame(filmes)
display(df_filmes)