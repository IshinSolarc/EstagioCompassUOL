import pandas as pd

caminho = '/volume/concert_tours_by_women.csv'
df = pd.read_csv(caminho)

df = df[[
    'Rank',
    'Actual gross',
    'Adjustedgross (in 2022 dollars)',
    'Artist',
    'Tour title',
    'Shows',
    'Average gross',
    'Year(s)'
]]

df[['Start year', 'End Year']] = df['Year(s)'].str.split('-', n=1, expand=True)
df = df.drop(columns=['Year(s)'])
if df['End Year'].isnull().any():
    df['End Year'] = df['Start year']

df = df[[
    'Rank',
    'Actual gross',
    'Adjustedgross (in 2022 dollars)',
    'Artist',
    'Tour title',
    'Shows',
    'Average gross',
    'Start year',
    'End Year'
]]

df[['Actual gross', 'Adjustedgross (in 2022 dollars)',  'Average gross']] = df[['Actual gross', 'Adjustedgross (in 2022 dollars)',  'Average gross']].replace(r'[^\d]', '', regex=True).astype(float)

df.to_csv('/volume/csv_limpo.csv', index=False)
print("Dados limpos salvos em /volume/csv_limpo.csv")