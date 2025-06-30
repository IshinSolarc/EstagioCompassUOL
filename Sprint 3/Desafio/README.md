# Etapas
### Etapa 1 - Limpeza do Input
##
1. Começamos importando a biblioteca pandas e utilizando a função read_csv para ler o arquivo CSV fornecido. 
   ```python
   import pandas as pd
   df = pd.read_csv('input.csv')
   ```
2. Em seguida, removemos as colunas desnecessárias do DataFrame, mantendo apenas as colunas relevantes para o processamento.
   ```python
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
   ```
3. Dividimos o dados de 'Year(s)' em duas colunas separadas, 'Start Year' e 'End Year', utilizando a função str.split() do pandas, n=1 para limitar a divisão a uma ocorrência e expand=True para criar duas colunas separadas. Além disso, tratamos os casos em que a coluna 'End year' pode estar vazia, preenchendo-a com o valor de 'Start year' para quando um tour ocorreu em um único ano.
   ```python
   df[['Start year', 'End year']] = df['Year(s)'].str.split('-', n=1, expand=True)
   df = df.drop(columns=['Year(s)'])
   if df['End year'].isnull().any():
       df['End year'] = df['Start year']
   ```
4. Organizamos as colunas do DataFrame para que fiquem na ordem desejada, movendo 'Start year' e 'End year' para o final.
   ```python
   df = df[[
    'Rank',
    'Actual gross',
    'Adjustedgross (in 2022 dollars)',
    'Artist',
    'Tour title',
    'Shows',
    'Average gross',
    'Start year',
    'End year'
   ]]
   ```
5. Por fim, removemos caracteres não numéricos das colunas 'Actual gross', 'Adjustedgross (in 2022 dollars)' e 'Average gross', convertendo-as para o tipo float. Isso garante que os valores estejam prontos para análise numérica.
   ```
   df[['Actual gross', 'Adjustedgross (in 2022 dollars)',  'Average gross']] = df[['Actual gross', 'Adjustedgross (in 2022 dollars)',  'Average gross']].replace(r'[^\d]', '', regex=True).astype(float)
    ```

6. Salvamos o DataFrame processado em um novo arquivo CSV chamado 'csv_limpo.csv'.
    ```python
    df.to_csv('/volume/csv_limpo.csv', index=False)
    print("Dados limpos salvos em /volume/csv_limpo.csv")
    ```

### Etapa 2 - Processamento dos dados e respostas
##
1. Começamos importando as bibliotecas pandas e matplotlib para análise e visualização dos dados, e lendo o arquivo `csv_limpo.csv` gerado na etapa anterior.
   ```python
   import pandas as pd
   import matplotlib.pyplot as plt
   df = pd.read_csv('/volume/csv_limpo.csv')
   ```
2. Respondemos às perguntas do desafio e salvamos as respostas em um arquivo texto:
   - **Q1:** Identificamos a artista que mais aparece na lista e possui a maior média de faturamento bruto (`Actual gross`).
   - **Q2:** Selecionamos as turnês que aconteceram em um único ano e encontramos a turnê com a maior média de faturamento bruto (`Average gross`).
   - **Q3:** Entre as turnês de um único ano, identificamos a artista com maior média de faturamento bruto.
   ```python
   with open('/volume/respostas.txt', 'w') as f:
       artista_mais_faturamento = df.groupby('Artist')['Actual gross'].mean().idxmax()
       media_faturamento = df.groupby('Artist')['Actual gross'].mean().max()
       f.write("Q1:\n\n")
       f.write(f"--- Artista com maior média de faturamento: {artista_mais_faturamento} (${media_faturamento:,.2f})\n")

       turne_ano_unico = df[df['Start year'] == df['End year']]
       turne_maior_media = turne_ano_unico.groupby('Tour title')['Average gross'].mean().idxmax()
       media_turne_maior = turne_ano_unico.groupby('Tour title')['Average gross'].mean().max()
       f.write("Q2:\n\n")
       f.write(f"--- Turnê com maior média de faturamento bruto em um único ano: {turne_maior_media} (${media_turne_maior:,.2f})\n")

       artista_ano_unico = turne_ano_unico.groupby('Artist')['Actual gross'].mean().idxmax()
       media_faturamento_ano_unico = turne_ano_unico.groupby('Artist')['Actual gross'].mean().max()
       f.write("Q3:\n\n")
       f.write(f"--- Artista com maior média de faturamento em turnês de um único ano: {artista_ano_unico} (${media_faturamento_ano_unico:,.2f})\n")
   ```
3. Geramos um gráfico de linhas mostrando o faturamento por ano da artista com maior somatório de faturamento bruto e salvamos como imagem.
   ```python
   artista_maior_faturamento = df.groupby('Artist')['Actual gross'].sum().idxmax()
   faturamento_por_ano = df[df['Artist'] == artista_maior_faturamento].groupby('Start year')['Actual gross'].sum()
   plt.plot(faturamento_por_ano.index, faturamento_por_ano.values, marker='o')
   plt.title(f"Faturamento por ano da turnê de {artista_maior_faturamento}")
   plt.xlabel('Ano')
   plt.ylabel('Faturamento Bruto (Actual gross)')
   plt.savefig('/volume/Q4.png')
   ```
4. Geramos um gráfico de colunas com as 5 artistas com mais shows na lista e salvamos como imagem.
   ```python
   top_artistas = df.groupby('Artist')['Shows'].sum().nlargest(5)
   top_artistas.plot(kind='bar', color='skyblue')
   plt.ylim(0, top_artistas.max() * 1.1)
   plt.title('Top 5 Artistas com Mais Shows')
   plt.xlabel('Artista')
   plt.xticks(rotation=0)
   plt.ylabel('Numero de Shows')
   plt.savefig('/volume/Q5.png')
   ```

### Etapa 3 - Dockerfile Limpeza
##
1. Criamos um arquivo chamado `Dockerfile` na pasta `limpeza` com o seguinte conteúdo:
   ```dockerfile
    FROM python:3.9

    WORKDIR /app

    RUN pip install pandas==2.0.3 numpy==1.24.3 matplotlib

    COPY . .

    CMD ["python", "etl.py"]
   ```
2. Nesse arquivo, definimos a imagem base como `python:3.9`, configuramos o diretório de trabalho para `/app`, instalamos as dependências necessárias (pandas, numpy e matplotlib), copiamos os arquivos do diretório atual para o contêiner e definimos o comando padrão para executar o script `etl.py`.

### Etapa 4 - Dockerfile Processamento
##
1. Criamos um arquivo chamado `Dockerfile` na pasta `processamento` com o seguinte conteúdo:
   ```dockerfile
    FROM python:3.9

    WORKDIR /app

    RUN mkdir -p /app/data

    RUN pip install pandas==2.0.3 numpy==1.24.3 matplotlib

    COPY . .

    CMD ["python", "job.py"]
   ```

2. Nesse arquivo, definimos a imagem base como `python:3.9`, configuramos o diretório de trabalho para `/app`, criamos um diretório `/app/data`, instalamos as dependências necessárias (pandas, numpy e matplotlib), copiamos os arquivos do diretório atual para o contêiner e definimos o comando padrão para executar o script `job.py`.

### Etapa 5 - Docker-Compose
##
1. Criamos um arquivo chamado `docker-compose.yml` na raiz do projeto com o seguinte conteúdo:
   ```yaml
   services:
        limpeza:
            build:
            context: ./limpeza
            dockerfile: Dockerfile
            volumes:
                - ./volume:/volume
            environment:
                - PYTHONUNBUFFERED=1
            container_name: limpeza-container

        analise:
            build:
            context: ./analise
            dockerfile: Dockerfile
            volumes:
                - ./volume:/volume
            depends_on:
                - limpeza
            environment:
                - PYTHONUNBUFFERED=1
            container_name: analise-container

2. Nesse arquivo, definimos dois serviços: `limpeza` e `analise`. O serviço `limpeza` constrói a imagem a partir do Dockerfile na pasta `limpeza`, monta o volume `/volume` para persistência de dados e define o nome do contêiner como `limpeza-container`. O serviço `analise` constrói a imagem a partir do Dockerfile na pasta `analise`, também monta o volume `/volume`, depende do serviço `limpeza` e define o nome do contêiner como `analise-container`.


# Evidências
## Execucação do Docker Compose
![Docker Compose](../Evidencias/EvidenciaDockerCompose.png)

## Arquivo CSV Limpo
![CSV Limpo](../Evidencias/EvidenciaCSVLimpo.png)

## Respostas do Desafio
![Respostas](../Evidencias/EvidenciaRespostas.png)

## Gráfico de Faturamento por Ano
![Faturamento por Ano](../Evidencias/EvidenciaFaturamentoPorAno.png)

## Gráfico de Top 5 Artistas com Mais Shows
![Top 5 Artistas](../Evidencias/EvidenciaTop5Artistas.png)