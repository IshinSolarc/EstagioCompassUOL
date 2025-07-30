import boto3
import os
import datetime

pasta_volume = './volume'

s3 = boto3.client('s3', region_name='us-east-1')
bucket = 'desafiocarlosnishi'

data_atual = datetime.datetime.now().strftime('%Y/%m/%d')

for arquivo in os.listdir(pasta_volume):
    caminho_arquivo = os.path.join(pasta_volume, arquivo)
    nome_arquivo = os.path.basename(caminho_arquivo)
    print(f"\nProcessando: {nome_arquivo}")
    
    caminho_s3 = ''
    if 'movies' in nome_arquivo.lower():
            caminho_s3 = f'Raw/Local/CSV/Movies/{data_atual}/{nome_arquivo}'
    elif 'series' in nome_arquivo.lower():
            caminho_s3 = f'Raw/Local/CSV/Series/{data_atual}/{nome_arquivo}'
    else:
          continue

    print(f"Caminho local: {caminho_arquivo}")
    print(f"Caminho S3: {caminho_s3}")
    
    s3.upload_file(caminho_arquivo, bucket, caminho_s3)
    print(f"Sucesso: {nome_arquivo} enviado para S3")
