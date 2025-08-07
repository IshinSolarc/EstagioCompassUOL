import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import input_file_name, regexp_extract

args = getResolvedOptions(sys.argv, [
    'JOB_NAME', 
    'S3_INPUT_PATH_MOVIES', 
    'S3_INPUT_PATH_SERIES',
    'S3_TARGET_PATH_MOVIES', 
    'S3_TARGET_PATH_SERIES'
])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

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

job.commit()
