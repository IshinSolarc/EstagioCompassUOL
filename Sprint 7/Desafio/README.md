# Entrega do Desafio - Sprint 7

1. Começamos com a criação do job no AWS Glue para processar os dados da camada Trusted e criar um modelo dimensional na camada Refined, com o nome `refined_job`.

2. O job foi configurado com as seguintes definições:
   - **IAM Role**: `AWSGlueServiceRole` (Com permissões para acessar o bucket S3 e o Glue)
   - **Script Path**: `s3://aws-glue-assets-025198856233-us-east-1/scripts/`
   - **Glue Version**: `4.0` (Não utilizando o 3.0 por necessidade do metodo 'make_date' do Spark 3.3)
   - **Worker Type**: `G.1X`
   - **Number of Workers**: `2`
   - **Job Timeout**: `60 minutos`

3. O job `refined_job` foi programado para processar os dados da camada Trusted e criar um modelo dimensional, realizando as seguintes operações:
   1. Leitura dos arquivos Parquet das tabelas `dadosfilmes` e `movies` da camada Trusted.
   2. Join entre as tabelas baseado no `imdb_id` e nas colunas de partição (ano, mês, dia).
   3. Filtragem para obter apenas os atores selecionados: Adam Sandler, Will Ferrell, Eddie Murphy, Jim Carrey e Robin Williams.
   4. Filtragem para obter apenas registros onde a profissão contém "actor".
   5. Criação das dimensões e fato do modelo dimensional:
      - **DimTempo**: Dimensão temporal com informações de data
      - **DimFilme**: Dimensão de filmes com informações detalhadas
      - **DimArtista**: Dimensão de artistas/atores
      - **FatoParticipacao**: Tabela fato com as participações dos atores nos filmes
   6. Escrita dos dados processados na camada Refined em formato Parquet.

   Foi utilizado os seguintes parâmetros de configuração:
   - **--S3_INPUT_PATH_MOVIES**: `s3://desafiocarlosnishi/Trusted/Local/Parquet/Movies/`
   - **--S3_INPUT_PATH_DADOSFILMES**: `s3://desafiocarlosnishi/Trusted/TMDB/Parquet/DadosFilmes/`
   - **--S3_REFINED_OUTPUT**: `s3://desafiocarlosnishi/Refined/`

4. O processamento criou um modelo dimensional otimizado com as seguintes características:
   - **DimTempo**: Contém informações temporais como ano, mês, dia, trimestre e dia da semana
   - **DimFilme**: Contém informações detalhadas dos filmes incluindo título, data de lançamento, orçamento, receita, etc.
   - **DimArtista**: Contém informações dos artistas como nome, ano de nascimento e falecimento
   - **FatoParticipacao**: Tabela central que conecta filmes, artistas e tempo, contendo informações sobre profissão e personagem

   **Resultado do Job Run:**

   ![](../Evidencias/EvidenciaJobRun.png)

5. Após o processamento, foram criadas as seguintes tabelas na camada Refined:

   **Dimensão Tempo (DimTempo):**

   ![](../Evidencias/EvidenciaDimTempo.png)

   **Dimensão Filme (DimFilme):**

   ![](../Evidencias/EvidenciaDimFilme.png)

   **Dimensão Artista (DimArtista):**

   ![](../Evidencias/EvidenciaDimArtista.png)

   **Fato Participação (FatoParticipacao):**

   ![](../Evidencias/EvidenciaFatoParticipacao.png)

6. Com essas tabelas, se forma o seguinte modelo dimensional:
   - O modelo organiza a participação de artistas, utilizando a `fato_participacao`, como o centro da estrutura.
   - Possui um esquema hibrido, com base formada em Star Schema e desnormalização, porém com conexões entre as dimensões com a DimTempo, tanto para auditoria quanto para análises temporais complexas que podem ser realizadas com a expansão do schema.

   ![](../Evidencias/DiagramaDimensional.png)

7. Em seguida é salvo as tabelas na camada Refined do bucket S3.

   ![](../Evidencias/EvidenciaS3.png)

8. Com o modelo dimensional inserido, foi possível realizar consultas analíticas utilizando o AWS Athena, permitindo realizar as analises.

   **Query de teste no AWS Athena:**

   ![](../Evidencias/EvidenciaQueryAthena.png)

9. O modelo dimensional criado permite análises como:
   - Quantidade de filmes por ator ao longo do tempo
   - Análise de receita e orçamento dos filmes por ator
   - Distribuição temporal das participações dos atores
   - Análise de popularidade e avaliações dos filmes por ator
   - Auditoria de quando houve nova ingestão de dados a partir da variável data_insercao_sk presente nas dimensões

10. O que pode ser mudado/melhorado:
   - Pode ser inserida uma abordagem de versionamento de dados, permitindo rastrear alterações ao longo do tempo, implementando SCD Tipo 2.
   - As participações podem ser particionadas por ano e mês da ingestão, facilitando consultas específicas e melhorando a performance, ao se preparar para grandes volumes de dados, logo que participações podem crescer rapidamente.
   - A inclusão de metadados adicionais, como as informações sobre a origem dos dados (ex: Banco origem) e a qualidade dos mesmos (ex: accuracy), pode ser considerada para melhorar a governança dos dados.
   - Criação de novas dimensões ou atributos nas dimensões existentes pode ser explorada para enriquecer novas análises que esse modelo dimensional não buscou suportar.

11. Resultado:

      O modelo dimensional criado a partir do ETL separa os dados de forma objetiva a permitir a execução das análises que foram propostas na entrega 1, porém ainda há espaço para melhorias e ajustes que podem ser feitos para otimizar ainda mais o desempenho e a usabilidade do modelo.