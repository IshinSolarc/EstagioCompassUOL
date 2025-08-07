import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import upper

## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'S3_INPUT_PATH', 'S3_TARGET_PATH'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

source_file = args['S3_INPUT_PATH']
target_path = args['S3_TARGET_PATH']

df = glueContext.create_dynamic_frame.from_options(
    "s3",
    {
        "paths": [
            source_file
        ]
    },
    "csv",
    {"withHeader" : True,
     "separator" : ","
    }
    )
df = df.toDF()

df.printSchema()
df = df.withColumn("nome", upper(df["nome"]))
print(f"Linhas: {df.count()}")

df_agrupado = df.groupBy("ano", "sexo").count()
df_agrupado = df_agrupado.orderBy(df_agrupado["ano"].desc())
df.show()

df_feminino = df.filter(df["sexo"] == "F")
df_feminino = df_feminino.groupBy("nome", "ano").count()
df_feminino = df_feminino.orderBy(df_feminino["count"].desc())
df_feminino.limit(1).show()

df_masculino = df.filter(df["sexo"] == "M")
df_masculino = df_masculino.groupBy("nome", "ano").count()
df_masculino = df_masculino.orderBy(df_masculino["count"].desc())
df_masculino.limit(1).show()

df_ano = df.groupBy("ano").count()
df_ano = df.orderBy("ano")
df_ano.limit(10).show()

df.write \
    .mode("overwrite") \
    .partitionBy("sexo", "ano") \
    .json(target_path)





job.commit()