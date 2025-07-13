import boto3


nome_bucket = 'bucketcarlosnishi'
nome_arquivo = 'Acessos_Banda_Larga_Fixa_2007-2010.csv'
nome_final = 'DadosDeAcesso.csv'

s3 = boto3.client('s3')

s3.upload_file(nome_arquivo, nome_bucket, nome_final)

print(f'Arquivo {nome_arquivo} enviado para o bucket {nome_bucket} com o nome {nome_final}.')