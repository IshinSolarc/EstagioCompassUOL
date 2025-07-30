# Introdução

Nesse desafio buscarei analisar o conjunto de dados de filmes, filtrando por 5 atores que são considerados ícones no cinema: Jim Carrey, Will Ferrell, Eddie Murphy, Robin Williams e Adam Sandler.
O objetivo é estudar a relação de performance entre esses atores, a partir dos filmes em que eles participaram **nas categorias de Comédia e Animação**(categoria do squad) presentes no arquivo fornecido, e encontrar as respostas para as seguintes analises:

1. Ranking de atores com mais filmes.
Nesse tópico, irei contar quantos filmes cada ator participou, identificando o ator com mais filmes e o ator com menos filmes.

2. Ranking de popularidade dos filmes que os atores participaram.
Nesse tópico, irei calcular a popularidade média dos filmes que os atores participaram, identificando qual ator tende participar em filmes mais populares e qual ator tende participar em filmes menos populares.

3. Ranking de notas dos filmes que os atores participaram.
Nesse tópico, irei calcular a nota média dos filmes que os atores participaram, identificando qual ator tende participar em filmes com notas mais altas e qual ator tende participar em filmes com notas mais baixas.

4. Correlação entre Popularidade e Nota por ator.
Nesse tópico, irei analisar a correlação entre a popularidade dos filmes e a nota média dos filmes que os atores participaram, identificando se existe uma tendência de que atores participem em filmes mais populares e com notas mais altas.

5. Linha do Tempo Comparativa
Nesse tópico, a partir da média de popularidade e nota dos filmes que os atores participaram, irei criar uma linha do tempo comparativa para visualizar a evolução da popularidade e nota dos filmes ao longo do tempo, permitindo identificar tendências e padrões. Essa etapa planeja aproveitar das ferramentas de visualização do AWS QuickSight.

6. Budget médio por ator.
Nesse tópico, irei calcular o budget médio dos filmes que os atores participaram, identificando qual ator tende participar em filmes com maior budget e qual ator tende participar em filmes com menor budget, utilizar de 'budget' para calcular o budget médio por ator, evitando filmes que não possuem 'budget'.

7. Lucro médio por ator.
Nesse tópico, irei calcular o lucro médio dos filmes que os atores participaram, identificando qual ator tende participar em filmes com maior lucro e qual ator tende participar em filmes com menor lucro, utilizar de 'budget' e 'revenue' para calcular o lucro, e em seguida calcular a média de lucro por ator, evitando filmes que não possuem 'budget' ou 'revenue'.

# Etapas
## Etapa 1: Envio dos CSVs para o S3
1. É iniciado a partir de um docker-compose que inicia o container citado no Dockerfile, possibilitando passar as variaveis de ambiente necessárias que serão utilizadas para acessar o bucket S3.
    ```yml
    x-variaveis-comuns: &variaveis-comuns
    AWS_DEFAULT_REGION: ${AWS_DEFAULT_REGION}
    AWS_ACCESS_KEY_ID: ${AWS_ACCESS_KEY_ID}
    AWS_SECRET_ACCESS_KEY: ${AWS_SECRET_ACCESS_KEY}
    AWS_SESSION_TOKEN: ${AWS_SESSION_TOKEN}

    services:
    etapa1:
        build:
        context: .
        dockerfile: DockerFile
        container_name: desafio-etapa1
        environment:
        <<: *variaveis-comuns
        volumes:
        - ./volume:/app/volume
    ```

2. O container é baseado na imagem do Python 3.11 e instala a biblioteca `boto3` para interagir com o AWS S3.

    ```Dockerfile
    FROM python:3.11-slim

    WORKDIR /app

    RUN pip install --no-cache-dir boto3

    COPY etapa1.py .

    COPY volume/ ./volume/

    CMD ["python", "etapa1.py"]
    ```

3. O script `etapa1.py` realiza o upload dos arquivos CSV, a partir do volume montado no container, para o bucket S3 especificado nas variáveis, similar da maneira como foi feita em Sprint 4, mas agora com a adição de uma lógica para organizar os arquivos em pastas e por data.

    ```python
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
    ```

4. Após executar o container, os arquivos CSV são enviados para o bucket S3 na estrutura `Raw/Local/CSV/Movies/{data_atual}/` e `Raw/Local/CSV/Series/{data_atual}/`, onde `{data_atual}` é a data atual no formato `YYYY/MM/DD`, separando nas pastas correspondentes a data.

    ![Evidências do Envio](../Evidencias/EvidenciasEnvio.png)

## Etapa 2: Enriquecimento via TMDB

1. Começando pelas configurações da função Lambda, para prevenir problemas de timeout, a função foi configurada com timeout de 4 minutos (embora esteja realizando o processo dentro de 2 minutos), e a memória foi aumentada para 2GB para permitir um processsamento mais rápido.

    ![Configuração da Função Lambda](../Evidencias/ConfiguracaoLambda.png)

2. Para permitir a função Lambda acessar o bucket S3, foi criada uma política de acesso no IAM, que concede permissão de leitura e escrita à função para o bucket S3 usado no desafio, `desafiocarlosnishi`, e atribui ela à função Lambda.
![Política de Acesso ao S3](../Evidencias/PoliticaAcessoS3.png)

    A política em formato JSON é a seguinte:
    ```json
    {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "s3:ListBucket",
                "Resource": "arn:aws:s3:::desafiocarlosnishi"
            },
            {
                "Effect": "Allow",
                "Action": [
                    "s3:GetObject",
                    "s3:PutObject"
                ],
                "Resource": "arn:aws:s3:::desafiocarlosnishi/*"
            }
        ]
    }
    ```


3. A função Lambda foi configurada com a variável de ambiente `TMDB_API_KEY`, que contém a chave de API do TMDB, permitindo que a função acesse os dados do TMDB para enriquecer os dados dos filmes.
![Configuração da Variável de Ambiente](../Evidencias/ConfiguracaoVariavelAmbiente.png)

4. Foi feito uma camada para a função Lambda, que contem as bibliotecas `pandas` e `requests`, necessárias para o processamento dos dados e requisições à API do TMDB. A camada foi criada a partir de um arquivo ZIP contendo as bibliotecas instaladas, e foi adicionada à função Lambda.
![Camada da Função Lambda](../Evidencias/CamadaLambda.png)

4. A função Lambda lê o arquivo CSV e acessa o bucket S3 conforme especificado na entrada do evento. Para os testes, foi criado um evento de teste no formato JSON com o seguinte formato:
    ```json
    {
    "bucket": "desafiocarlosnishi",
    "arquivo_filmes": "Raw/Local/CSV/Movies/2025-07-24/movies.csv"
    }
    ```

5. O código da função Lambda realiza o seguinte processo:

    **Inicialização e configuração da função**:
    ```python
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
        data_atual = datetime.datetime.now().strftime('%Y/%m/%d')
        chave_TMDB = os.environ['TMDB_API_KEY']
        
        if not chave_TMDB:
            raise ValueError("A variável de ambiente TMDB_API_KEY não está definida.")
    ```

    **Carregamento do arquivo CSV do S3 e aplicação dos filtros**:
    ```python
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
    ```

    **Configuração das variáveis para limitar arquivos de até 100 entradas**:
    ```python
        # variaveis para limitar 100 entradas por arquivo
        max_entradas_por_arquivo = 100
        entrada_atual = 0
        arquivo_atual = 0
        # Dicionário para armazenar os dados dos filmes
        dados_filmes_tmdb = {}
    ```

    **Loop principal para enriquecimento via API TMDB com sistema de retry**:
    ```python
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
    ```

    **Controle de salvamento em lotes no S3**:
    ```python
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
    ```

    **Finalização e retorno**:
    ```python
        return {
            'statusCode': 200,
            'body': json.dumps('Processo realizado com sucesso!')
        }
    ```
7. Após a execução da função Lambda, os arquivos JSON contendo os dados enriquecidos dos filmes foram salvos no bucket S3, na pasta `Raw/TMDB/JSON/{data_atual}/`, onde `{data_atual}` é a data atual no formato `YYYY-MM-DD`, com cada arquivo contendo até 100 entradas de filmes enriquecidos com dados do TMDB.
![![Evidências do Enriquecimento](../Evidencias/EvidenciasEnriquecimento.png)](../Evidencias/EvidenciasEnriquecimento.png)