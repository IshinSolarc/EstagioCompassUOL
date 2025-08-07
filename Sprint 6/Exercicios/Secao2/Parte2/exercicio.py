
# Etapa 1

from pyspark.sql import SparkSession
from pyspark import SparkContext, SQLContext
from pyspark.sql.functions import rand, when, floor

spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercicio Intro") \
    .getOrCreate()
    
df_nomes = spark.read.csv("nomes_aleatorios.txt", header=False, inferSchema=True)
df_nomes.show(5)

# Etapa 2
df_nomes = df_nomes.withColumnRenamed("_c0", "Nomes")
df_nomes.printSchema()
df_nomes.show(10)

# Etapa 3
valores_escolaridade = ["Fundamental", "Medio", "Superio"]
df_nomes = df_nomes.withColumn("Escolaridade", 
    when(rand() < 1/3, valores_escolaridade[0])
    .when(rand() < 2/3, valores_escolaridade[1]
    ).otherwise(valores_escolaridade[2])
)

# Etapa 4
paises_America_do_Sul = ["Argentina", "Bolívia", "Brasil", "Chile", "Colômbia", "Equador",
                         "Guiana", "Paraguai", "Peru", "Suriname", "Uruguai", "Venezuela", "Guiana Francesa"]

df_nomes = df_nomes.withColumn("Pais", 
    when(rand() < 1/13, paises_America_do_Sul[0])
    .when(rand() < 2/13, paises_America_do_Sul[1])
    .when(rand() < 3/13, paises_America_do_Sul[2])
    .when(rand() < 4/13, paises_America_do_Sul[3])
    .when(rand() < 5/13, paises_America_do_Sul[4])
    .when(rand() < 6/13, paises_America_do_Sul[5])
    .when(rand() < 7/13, paises_America_do_Sul[6])
    .when(rand() < 8/13, paises_America_do_Sul[7])
    .when(rand() < 9/13, paises_America_do_Sul[8])
    .when(rand() < 10/13, paises_America_do_Sul[9])
    .when(rand() < 11/13, paises_America_do_Sul[10])
    .when(rand() < 12/13, paises_America_do_Sul[11])
    .otherwise(paises_America_do_Sul[12])
)

# Etapa 5
ano_minimo = 1945
ano_maximo = 2010
df_nomes = df_nomes.withColumn("AnoNascimento", floor(rand() * (ano_maximo - ano_minimo) + ano_minimo))

# Etapa 6
df_select = df_nomes.select("Nomes", "Escolaridade", "Pais", "AnoNascimento") \
    .where(df_nomes.AnoNascimento >= 2001)    
df_select.show(10)

# Etapa 7
df_nomes.createOrReplaceTempView("pessoas")
spark.sql("select * from pessoas where AnoNascimento >= 2001").show(10)

# Etapa 8
numero_Millenials = df_nomes.filter((df_nomes.AnoNascimento >= 1980) 
                                  & (df_nomes.AnoNascimento <= 1994)).count()
print(f"Número de Millenials: {numero_Millenials}")

# Etapa 9
numero_Millenials_SQL = spark.sql("select count(*) as numero_Millenials from pessoas where AnoNascimento >= 1980 and AnoNascimento <= 1994").collect()[0]['numero_Millenials']
print(f"Número de Millenials (SQL): {numero_Millenials_SQL}")

# Etapa 10
# BabyBoomers: 1944-1964
# Geração X: 1965-1979
# Millennials: 1980-1994
# Geração Z: 1995-2015
df_nomes.createOrReplaceTempView("nomes")
query = """
SELECT 
Pais,
    CASE
        WHEN AnoNascimento BETWEEN 1944 AND 1964 THEN 'BabyBoomers'
        WHEN AnoNascimento BETWEEN 1965 AND 1979 THEN 'Geração X'
        WHEN AnoNascimento BETWEEN 1980 AND 1994 THEN 'Millennials'
        WHEN AnoNascimento BETWEEN 1995 AND 2015 THEN 'Geração Z'
        ELSE 'Outra Geração'
    END AS Geracao,
    COUNT(*) AS Quantidade
FROM nomes
GROUP BY Pais,
    CASE
        WHEN AnoNascimento BETWEEN 1944 AND 1964 THEN 'BabyBoomers'
        WHEN AnoNascimento BETWEEN 1965 AND 1979 THEN 'Geração X'
        WHEN AnoNascimento BETWEEN 1980 AND 1994 THEN 'Millennials'
        WHEN AnoNascimento BETWEEN 1995 AND 2015 THEN 'Geração Z'
        ELSE 'Outra Geração'
    END
ORDER BY Pais, Geracao, Quantidade DESC
"""
df_geracoes = spark.sql(query)
df_geracoes.show()