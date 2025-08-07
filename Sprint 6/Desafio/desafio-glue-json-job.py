import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, lit, when, input_file_name, regexp_extract

args = getResolvedOptions(sys.argv, [
    'JOB_NAME',
    'S3_INPUT_PATH',
    'S3_TARGET_PATH'
])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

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

job.commit()
