import json
import pandas as pd
import boto3
import datetime
import os
import time
import requests

def lambda_handler(event, context):
    print("Iniciado")
    #Inicialização
    s3 = boto3.client('s3')

    nome_bucket = event['bucket']
    arquivo_filmes = event['arquivo_filmes']
    data_atual = datetime.datetime.now().strftime('%Y-%m-%d')
    chave_TMDB = os.environ['TMDB_API_KEY']
    
    if not chave_TMDB:
        raise ValueError("A variável de ambiente TMDB_API_KEY não está definida.")
    
    #Recuperar os dados do bucket para o dataframe
    objeto = s3.get_object(Bucket=nome_bucket, Key=arquivo_filmes)
    df = pd.read_csv(objeto['Body'], sep='|', low_memory=True)
    print(f'Arquivo carregado: {arquivo_filmes}')

    #Filtrar para apenas os atores selecionados
    atores = ['Jim Carrey', 'Will Ferrell', 'Eddie Murphy', 'Robin Williams', 'Adam Sandler']
    df = df[df['nomeArtista'].isin(atores)]

    #Filtrar apenas para os que tem alguma das categorias do squad(Comedia/Animação)
    df = df[df['genero'].str.contains('Comedy|Animation', na=False, regex=True)]

    #Filtrar apenas para filmes que atuaram como atores
    df = df[df['profissao'].str.contains('actor', na=False, regex=False)]

    print(f'Quantidade de filmes filtrados: {len(df)}')

    # variaveis para limitar 100 entradas por arquivo
    max_entradas_por_arquivo = 100
    entrada_atual = 0
    arquivo_atual = 0
    # Dicionário para armazenar os dados dos filmes
    dados_filmes_tmdb = {}
    
    # Para cada filme, requisitar os dados do TMDB e armazenar no dicionário.
    # Caso a requisição falhe, tentar novamente até 3 vezes.
    # Cada 100 entradas ou último filme, salvar em um novo arquivo JSON no S3.
    for id_filme in df['id']:
        for tentativa in range(3):
            sucesso = False
            time.sleep(0.3)
            try:
                url = f'https://api.themoviedb.org/3/movie/{id_filme}?api_key={chave_TMDB}&language=pt-BR'
                response = requests.get(url)
                response.raise_for_status()
                dados = response.json()

                # Remover campos campos aninhados
                campos_aninhados = ['genres', 'production_companies', 'spoken_languages', 'belongs_to_collection', 'production_countries']
                for campo in campos_aninhados:
                    dados.pop(campo, None)
            
                if isinstance(dados.get('origin_country'), list):
                    dados['origin_country'] = dados['origin_country'][0] if dados['origin_country'] else None
                
                dados_filmes_tmdb[dados.get('imdb_id', id_filme)] = dados
                sucesso = True
                entrada_atual += 1
                break
            except:
                ## Erro tentar novamente
                pass
            if sucesso:
                break
            elif tentativa == 2:
                raise Exception(f"Erro ao requisitar dados do filme ID: {id_filme} após 3 tentativas.")

        # Verifica se atingiu o limite de entradas por arquivo ou se é o último filme
        if entrada_atual == max_entradas_por_arquivo or id_filme == df['id'].iloc[-1]:
            arquivo_atual += 1
            nome_arquivo = f'TMDB-Filmes-{arquivo_atual}.json'
            caminho_json = f'Raw/TMDB/JSON/{data_atual}/{nome_arquivo}'
            s3.put_object(Bucket=nome_bucket,
                 Key=caminho_json, 
                 Body=json.dumps(list(dados_filmes_tmdb.values()), ensure_ascii=False, indent=2))
            # Resetando as variáveis para o próximo arquivo
            dados_filmes_tmdb = {}
            entrada_atual = 0
    
    return {
        'statusCode': 200,
        'body': json.dumps('Processo realizado com sucesso!')
    }
