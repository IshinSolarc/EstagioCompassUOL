import boto3
import pandas as pd


nome_bucket = 'bucketcarlosnishi'
nome_arquivo = 'DadosDeAcesso.csv'
s3 = boto3.client('s3')

arquivo = s3.get_object(Bucket=nome_bucket, Key=nome_arquivo)

df = pd.read_csv(arquivo['Body'], sep=';')

print(f'Arquivo {nome_arquivo} baixado do bucket {nome_bucket}.')

# Quantos acessos houve por estado (UF) em 2010 para conexões xDSL
df_questionamento1 = df.copy()
df_questionamento1['Acessos'] = df_questionamento1['Acessos'].astype(int)
df_questionamento1['UF'] = df_questionamento1['UF'].str.lower()
df_questionamento1['Data'] = pd.to_datetime(df_questionamento1[['Ano', 'Mês']].assign(DIA=1))