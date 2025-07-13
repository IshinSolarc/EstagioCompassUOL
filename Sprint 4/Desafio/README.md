# Etapas
### Etapa 1 - Inserir Dados no S3
##
1. Começamos importando a biblioteca boto3 para interagir com os serviços da AWS.
   ```python
   import boto3
   ```
2. Definimos as variáveis necessárias para o upload do arquivo CSV para o bucket S3.
   ```python
   nome_bucket = 'bucketcarlosnishi'
   nome_arquivo = 'Acessos_Banda_Larga_Fixa_2007-2010.csv'
   nome_final = 'DadosDeAcesso.csv'
   ```
3. Criamos um cliente S3 e realizamos o upload do arquivo para o bucket especificado.
   ```python
   s3 = boto3.client('s3')
   s3.upload_file(nome_arquivo, nome_bucket, nome_final)
   print(f'Arquivo {nome_arquivo} enviado para o bucket {nome_bucket} com o nome {nome_final}.')
   ```

### Etapa 2 - Questionamentos e Respostas
##
1. Importamos as bibliotecas necessárias e configuramos a conexão com o S3 para ler o arquivo de dados.
   ```python
   import boto3
   import pandas as pd
   import matplotlib.pyplot as plt
   import os

   nome_bucket = 'bucketcarlosnishi'
   nome_arquivo = 'DadosDeAcesso.csv'
   s3 = boto3.client('s3')
   objeto_arquivo = s3.get_object(Bucket=nome_bucket, Key=nome_arquivo)
   df = pd.read_csv(objeto_arquivo['Body'], sep=';')
   ```
2. **Questionamento 1:** Analisamos quantos acessos houve por UF em 2010 para conexões xDSL.
   - Normalizamos os dados convertendo a coluna 'Acessos' para inteiro e padronizando as UFs.
   - Filtramos os dados para o ano de 2010 e tecnologia xDSL.
   - Agregamos por UF somando os acessos e criamos uma coluna indicativa para acessos superiores a 100 mil.
   - Geramos um gráfico e salvamos os resultados.
   ```python
   filtro = (df_questionamento1['Ano'] == 2010) & (df_questionamento1['Tecnologia'] == 'xDSL')
   df_q1_filtrado = df_questionamento1[filtro]
   df_q1_agregado = df_q1_filtrado.groupby('UF', as_index=False)['Acessos'].sum()
   df_q1_agregado['Mais de 100 mil'] = df_q1_agregado['Acessos'] > 100000
   ```
3. **Questionamento 2:** Analisamos a distribuição de acessos por faixa de velocidade no estado de São Paulo.
   - Filtramos os dados para o estado de São Paulo.
   - Agregamos por faixa de velocidade e calculamos o percentual de distribuição.
   - Geramos um gráfico e salvamos os resultados.
   ```python
   filtro_sp = df_questionamento2['UF'] == 'SP'
   df_q2_filtrado = df_questionamento2[filtro_sp]
   df_q2_agregado = df_q2_filtrado.groupby('Faixa de Velocidade', as_index=False)['Acessos'].sum()
   df_q2_agregado['Percentual'] = (df_q2_agregado['Acessos'] / total_acessos_sp * 100).round(2)
   ```
4. **Questionamento 3:** Calculamos a média de acessos por tipo de tecnologia nas empresas do grupo "OI" em 2010.
   - Filtramos para o grupo "OI" e ano 2010.
   - Agregamos por tecnologia calculando média, soma total e quantidade de registros.
   - Geramos um gráfico e salvamos os resultados.
   ```python
   filtro_oi_2010 = (df_questionamento3['Grupo Econômico'] == 'OI') & (df_questionamento3['Ano'] == 2010)
   df_q3_filtrado = df_questionamento3[filtro_oi_2010]
   df_q3_agregado = df_q3_filtrado.groupby('Tecnologia', as_index=False).agg({
       'Acessos': ['mean', 'sum', 'count']
   }).round(2)
   ```

### Etapa 3 - Envio dos Dados para o S3
##
1. Após gerar todos os arquivos de resultados (CSVs e gráficos), enviamos todos os arquivos da pasta `resultados` para o bucket S3.
   ```python
   for arquivo in os.listdir(pasta_resultados):
       caminho_arquivo = os.path.join(pasta_resultados, arquivo)
       s3.upload_file(caminho_arquivo, nome_bucket, f'resultados/{arquivo}')
       print(f'Arquivo {arquivo} enviado para o bucket {nome_bucket}.')
   ```


# Evidências
## Evidencia Bucket S3
![Evidencia Bucket S3](../Evidencias/EvidenciaBucket.png)

## Evidencia Conteudo no S3
![Evidencia Conteudo no S3](../Evidencias/EvidenciaConteudoBucket.png)

## Resultados do Desafio no S3
![Resultados no S3](../Evidencias/EvidenciaResultadosNoBucket.png)

## Respostas do Desafio
1. Questionamento 1 - Quantos acessos houve por UF em 2010 para conexões xDSL?
   [Resposta CSV](../Evidencias/q1_resultados.csv)
   ![Resposta Gráfico](../Evidencias/q1_grafico.png)

2. Questionamento 2 - Qual a distribuição de acessos por faixa de velocidade no estado de São Paulo?
   [Resposta CSV](../Evidencias/q2_resultados.csv)
   ![Resposta Gráfico](../Evidencias/q2_grafico.png)

3. Questionamento 3 - Qual a média de acessos por tipo de tecnologia nas empresas do grupo "OI" em 2010?
   [Resposta CSV](../Evidencias/q3_resultados.csv)
   ![Resposta Gráfico](../Evidencias/q3_grafico.png)

## Evidências

![Evidencia Bucket S3](../Evidencias/EvidenciaBucket.png)
![Evidencia Conteudo no S3](../Evidencias/EvidenciaConteudoBucket.png)
![Resultados no S3](../Evidencias/EvidenciaResultadosNoBucket.png)
