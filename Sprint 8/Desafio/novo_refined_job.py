import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as func

## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'S3_INPUT_PATH_MOVIES', 'S3_INPUT_PATH_DADOSFILMES', 'S3_REFINED_OUTPUT'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

dados_filmes = spark.read.parquet(args['S3_INPUT_PATH_DADOSFILMES']).alias("df_filmes")
dados_movies = spark.read.parquet(args['S3_INPUT_PATH_MOVIES']).alias("df_movies")

# Drop de id do TMDB e join baseado no imdb_id
dados_filmes = dados_filmes.drop("id")
condicoes_join = (
    (dados_filmes["imdb_id"] == dados_movies["id"]) &
    (dados_filmes["ano"] == dados_movies["ano"]) &
    (dados_filmes["mes"] == dados_movies["mes"]) &
    (dados_filmes["dia"] == dados_movies["dia"])
)
df_base = dados_filmes.join(dados_movies, condicoes_join, "left")

# Drop das variaveis de partição de um dos lados para não ter repetição de coluna
df_base = df_base.withColumn("ano_particao", dados_filmes.ano) \
                 .withColumn("mes_particao", dados_filmes.mes) \
                 .withColumn("dia_particao", dados_filmes.dia) \
                 .drop(dados_filmes.ano) \
                 .drop(dados_filmes.mes) \
                 .drop(dados_filmes.dia) \
                 .drop(dados_movies.ano) \
                 .drop(dados_movies.mes) \
                 .drop(dados_movies.dia)

# Filtragem para obter apenas os atores selecionados e apenas em momentos que atuaram como atores
lista_atores = ["Adam Sandler", "Will Ferrell", "Eddie Murphy", "Jim Carrey", "Robin Williams"]
df_base = df_base.filter(func.col("nomeArtista").isin(lista_atores))
df_base = df_base.filter(func.col("profissao").contains("actor"))

# Tratamento de dados para otimização dimensional
df_base = df_base.withColumn(
    "anoNascimento",
    func.when(func.col("anoNascimento") == "\\N", None)
     .otherwise(func.col("anoNascimento").cast("int"))
).withColumn(
    "anoFalecimento",
    func.when(func.col("anoFalecimento") == "\\N", None)
     .otherwise(func.col("anoFalecimento").cast("int"))
).withColumn(
    "ano_particao",
    func.col("ano_particao").cast("int")
).withColumn(
    "mes_particao",
    func.col("mes_particao").cast("int")
).withColumn(
    "dia_particao",
    func.col("dia_particao").cast("int")
).withColumn(
    "release_date",
    func.col("release_date").cast("date")
)



# DimTempo
datas_particao = df_base.select(
    func.col("ano_particao").alias("ano"),
    func.col("mes_particao").alias("mes"),
    func.col("dia_particao").alias("dia")
)

# Quebrando release_date em variaveis separadas
datas_lancamento = df_base.filter(func.col("release_date").isNotNull()).select(
    func.year(func.col("release_date")).alias("ano"),
    func.month(func.col("release_date")).alias("mes"),
    func.dayofmonth(func.col("release_date")).alias("dia")
)

# Criação da dim_tempo
dim_tempo = (
    datas_particao.union(datas_lancamento)
    .dropDuplicates()
    .withColumn("trimestre", func.quarter(func.make_date(func.col("ano"), func.col("mes"), func.col("dia"))))
    .withColumn("dia_semana", func.dayofweek(func.make_date(func.col("ano"), func.col("mes"), func.col("dia"))))
    .withColumn("tempo_sk", func.monotonically_increasing_id())
)

# Unindo a dimensão tempo para repassar o tempo_sk
condicao_join_tempo = (df_base.ano_particao == dim_tempo.ano) & \
                      (df_base.mes_particao == dim_tempo.mes) & \
                      (df_base.dia_particao == dim_tempo.dia)

          
df_base = df_base.join(dim_tempo, condicao_join_tempo, "left") \
                 .drop("ano", "mes", "dia", "ano_particao", "mes_particao", "dia_particao")

# df para evitar duplicidades
df_filmes_unicos = df_base.select(
    func.col("id").alias("id_tmdb"),
    func.col("tituloPincipal").alias("titulo_principal"),
    func.col("tituloOriginal").alias("titulo_original"),
    func.col("release_date").alias("data_lancamento"),
    func.col("original_language").alias("lingua_original"),
    func.col("vote_average").alias("nota_media"),
    func.col("vote_count").alias("numero_votos"),
    func.col("budget").alias("orcamento"),
    func.col("revenue").alias("receita"),
    func.col("popularity").alias("popularidade"),
    func.col("runtime").alias("tempo_minutos"),
    func.col("tempo_sk").alias("data_insercao_sk")
).dropDuplicates(["id_tmdb"])


# tabela dim_filme
dim_filme = (
    df_filmes_unicos.select(
        "id_tmdb",
        "titulo_principal",
        "titulo_original",
        "lingua_original",
        "data_insercao_sk"
    )
    .withColumn("filme_sk", func.monotonically_increasing_id())
)


cond_join_lancamento = (func.year(func.to_date(func.col("data_lancamento"))) == func.col("dt.ano")) & \
                       (func.month(func.to_date(func.col("data_lancamento"))) == func.col("dt.mes")) & \
                       (func.dayofmonth(func.to_date(func.col("data_lancamento"))) == func.col("dt.dia"))

# tabela fato_filmes
fato_filmes = (
    df_filmes_unicos.join(dim_filme, ["id_tmdb"], "inner")
    .drop(dim_filme.data_insercao_sk)
    .join(dim_tempo.alias("dt"), cond_join_lancamento, "left")
    .select(
        func.monotonically_increasing_id().alias("fato_filme_id"),
        func.col("filme_sk"),
        func.col("dt.tempo_sk").alias("data_lancamento_sk"),
        func.col("data_insercao_sk"),
        func.col("orcamento"),
        func.col("receita"),
        func.col("numero_votos"),
        func.col("nota_media"),
        func.col("popularidade"),
        func.col("tempo_minutos")
    )
)

# tabela dim_artista
dim_artista = (
    df_base.select(
        func.col("nomeArtista").alias("nome_artista"),
        "anoNascimento",
        "anoFalecimento",
        "generoArtista",
        func.col("tempo_sk").alias("data_insercao_sk")
    )
    .dropDuplicates(["nome_artista", "anoNascimento"])
    .withColumn("artista_sk", func.monotonically_increasing_id())
)


# tabela fato_participacao
fato_participacao = (
    df_base.alias("base")
           .join(dim_filme.alias("filme"), func.col("base.id") == func.col("filme.id_tmdb"), "left")
           .join(dim_artista.alias("artista"), 
                 (func.col("base.nomeArtista") == func.col("artista.nome_artista")) & \
                 (func.col("base.anoNascimento") == func.col("artista.anoNascimento")), 
                 "left")
           .select(
               func.monotonically_increasing_id().alias("fato_participacao_id"),
               func.col("filme.filme_sk"),
               func.col("artista.artista_sk"),
               func.col("base.profissao"),
               func.col("base.personagem"),
               func.col("base.tempo_sk").alias("data_insercao_sk")
           )
)

output_path = args['S3_REFINED_OUTPUT']

# Escrita na camada refined
dim_tempo.write.mode("overwrite").parquet(output_path + 'DimTempo/')
dim_filme.write.mode("overwrite").parquet(output_path + 'DimFilme/') 
dim_artista.write.mode("overwrite").parquet(output_path + 'DimArtista/')
fato_filmes.write.mode("overwrite").parquet(output_path + 'FatoFilmes/')
fato_participacao.write.mode("overwrite").parquet(output_path + 'FatoParticipacao/')

job.commit()