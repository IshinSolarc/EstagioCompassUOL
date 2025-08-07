# Entrega 3 do Desafio

1. Começamos com a criação dos dois jobs no AWS Glue: um para processar os arquivos CSV e outro para processar os arquivos JSON de enriquecimento dos dados,
o primeiro com o nome `desafio-glue-csv-job` e o segundo com o nome `desafio-glue-json-job`.

2. Ambos foram configurados com as seguintes definições:
   - **IAM Role**: `AWSGlueServiceRole` (Com permissões para acessar o bucket S3 e o Glue)
   - **Script Path**: `s3://aws-glue-assets-025198856233-us-east-1/scripts/`
   - **Glue Version**: `3.0`
   - **Worker Type**: `G.1X`
   - **Number of Workers**: `2`
   - **Job Timeout**: `60 minutos`

3. O job `desafio-glue-csv-job` foi programado para processar os arquivos CSV, realizando as seguintes operações:
   1. Leitura dos arquivos CSV do bucket S3 na camada `Raw`.
   2. Extração do caminho completo do arquivo.
   3. Extração de ano, mês e dia a partir do caminho.
   4. Conversão dos dados para o formato Parquet.
   5. Escrita dos dados convertidos de volta no bucket S3 na camada `Trusted`, com particionamento por ano, mês e dia.
   6. Foi utilizado os seguintes parâmetros de configuração (Evidencia dos parametros pode ser vista na evidencia do job run):
     - **--S3_INPUT_PATH_MOVIES**: `s3://desafiocarlosnishi/Raw/Local/CSV/Movies/`
     - **--S3_TARGET_PATH_MOVIES**: `s3://desafiocarlosnishi/Raw/Local/CSV/Series/`
     - **--S3_INPUT_PATH_SERIES**: `s3://desafiocarlosnishi/Raw/Local/CSV/Series/`
     - **--S3_TARGET_PATH_SERIES**: `s3://desafiocarlosnishi/Raw/Local/CSV/Series/`

    **Script**
    ```python
    # Caminhos
    caminho_path_movies = args['S3_INPUT_PATH_MOVIES']
    caminho_target_movies = args['S3_TARGET_PATH_MOVIES']

    # Leitura dos CSVs
    df_movies = spark.read \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .option("recursiveFileLookup", "true") \
        .option("sep", "|") \
        .option("basePath", caminho_path_movies) \
        .csv(caminho_path_movies)

    # Extração do caminho completo do arquivo
    df_movies = df_movies.withColumn("file_path", input_file_name())

    # Extração de ano, mês e dia a partir do caminho
    df_movies = df_movies.withColumn("ano", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 1)) \
                            .withColumn("mes", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 2)) \
                            .withColumn("dia", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 3)) \
                            .drop("file_path")

    # Escrita em Parquet particionado por ano, mês e dia
    df_movies.write.mode("overwrite") \
            .partitionBy("ano", "mes", "dia") \
            .parquet(caminho_target_movies)

    # Caminhos
    caminho_absoluto_series = args['S3_INPUT_PATH_SERIES']
    caminho_target_series = args['S3_TARGET_PATH_SERIES']

    # Leitura dos CSVs
    df_series = spark.read \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .option("recursiveFileLookup", "true") \
        .option("sep", "|") \
        .option("basePath", caminho_absoluto_series) \
        .csv(caminho_absoluto_series)

    # Extração do caminho completo do arquivo
    df_series = df_series.withColumn("file_path", input_file_name())

    # Extração de ano, mês e dia a partir do caminho
    df_series = df_series.withColumn("ano", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 1)) \
                            .withColumn("mes", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 2)) \
                            .withColumn("dia", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 3)) \
                            .drop("file_path")

    # Escrita em Parquet particionado por ano, mês e dia
    df_series.write.mode("overwrite") \
        .partitionBy("ano", "mes", "dia") \
        .parquet(caminho_target_series)
    ```

4. O job `desafio-glue-json-job` foi programado para processar os arquivos JSON, realizando as seguintes operações:
    1. Leitura dos arquivos JSON do bucket S3 na camada `Raw`.
    2. Extração do caminho completo do arquivo.
    3. Extração de ano, mês e dia a partir do caminho.
    4. Padronização dos dados que podem conter campos nulos, e adição de colunas extras para interpretação dos dados.
    5. Conversão dos dados para o formato Parquet.
    6. Escrita dos dados convertidos de volta no bucket S3 na camada `Trusted`, com particionamento por ano, mês e dia.
    7. Foi utilizado os seguintes parâmetros de configuração (Evidencia dos parametros pode ser vista na evidencia do job run):
    - **--S3_INPUT_PATH**: `s3://desafiocarlosnishi/Raw/TMDB/JSON/`
    - **--S3_TARGET_PATH**: `s3://desafiocarlosnishi/Trusted/TMDB/Parquet/DadosFilmes`
    **Script**
    ```python
    # Caminhos
    caminho_absoluto_dados = args['S3_INPUT_PATH']
    caminho_target = args['S3_TARGET_PATH']

    # Leitura dos JSONs
    df = spark.read \
        .option("recursiveFileLookup", "true") \
        .option("multiline", "true") \
        .option("basePath", caminho_absoluto_dados) \
        .json(caminho_absoluto_dados)

    # Extração do caminho completo do arquivo
    df = df.withColumn("file_path", input_file_name())

    # Extração de ano, mês e dia a partir do caminho
    df = df.withColumn("ano", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 1)) \
        .withColumn("mes", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 2)) \
        .withColumn("dia", regexp_extract("file_path", r"/(\d{4})/(\d{2})/(\d{2})/", 3)) \
        .drop("file_path")

    # Tratamento de campos nulos
    df = df.withColumn("budget", when(col("budget").isNull(), lit(0)).otherwise(col("budget"))) \
        .withColumn("has_budget", (col("budget") > 0)) \
        .withColumn("revenue", when(col("revenue").isNull(), lit(0)).otherwise(col("revenue"))) \
        .withColumn("has_revenue", (col("revenue") > 0)) \
        .withColumn(
            "tagline",
            when(
                (col("tagline").isNull()) | (col("tagline") == ""),
                "sem tagline"
            ).otherwise(col("tagline"))
        ) \
        .withColumn(
            "homepage",
            when(
                (col("homepage").isNull()) | (col("homepage") == ""),
                "sem site"
            ).otherwise(col("homepage"))
        ) \
        .withColumn(
            "overview",
            when(
                (col("overview").isNull()) | (col("overview") == ""),
                "sem overview"
            ).otherwise(col("overview"))
        )

    # Escrita em Parquet particionado por ano, mês e dia
    df.write.mode("overwrite") \
        .partitionBy("ano", "mes", "dia") \
        .parquet(caminho_target)
    ```

5. Ambos os jobs fazem o processamento dos dados em todas as datas que estão disponíveis no diretorio de input, produzindo os arquivos Parquet na camada `Trusted` do bucket S3, particionados por ano, mês e dia.

    **Resultado do Job Run do CSV:**
    ![](../Evidencias/EvidenciaJobRunCSV.png)

    **Resultado do Job Run do JSON:**
    ![](../Evidencias/EvidenciaJobRunJSON.png)

     **Resultado do processamento dos dados de filmes:**
    ![](../Evidencias/EvidenciaResultadoMovies.png)

    **Resultado do processamento dos dados de séries:**
    ![](../Evidencias/EvidenciaResultadoSeries.png)

    **Resultado do processamento dos dados de filmes do TMDB:**
    ![](../Evidencias/EvidenciaResultadoDadosFilmes.png)

6. Após isso, foi rodado um crawler do AWS Glue para catalogar os dados nos diretorios `Trusted/TMDB/Parquet/DadosFilmes` e `Trusted/Local/CSV/Movies` e `Trusted/Local/CSV/Series`, criando as tabelas correspondentes no catálogo do Glue.

    **Crawler do AWS Glue:**
    ![](../Evidencias/EvidenciaCrawler.png)

    **Tabelas criadas no catálogo do Glue:**
    ![](../Evidencias/EvidenciaTables.png)

    **Tabela de dados de filmes:**

    ![](../Evidencias/EvidenciaTableMovies.png)

    **Tabela de dados de séries:**

    ![](../Evidencias/EvidenciaTableSeries.png)

    **Tabela de dados de filmes do TMDB:**

    ![](../Evidencias/EvidenciaTableDadosFilmes.png)


7. Com isso, foi possível realizar consultas SQL utilizando o AWS Athena, permitindo a confirmação de que os dados foram processados.

    **Query de teste no AWS Athena:**
    ![](../Evidencias/EvidenciaQueryAthena.png)