# Entrega do Desafio - Sprint 8
## Novo Modelo Dimensional
![Modelo_Dimensional](../Evidencias/Modelo_Dimensional.png)
Neste novo modelo dimensional, foi corrigido o problema identificado no modelo anterior, em que a tabela `dim_filme` possuía dados que deveriam ser uma tabela fato. A tabela `dim_filme` foi separada em duas tabelas: `dim_filme` e `fato_filmes` para melhor representar a relação entre filmes e suas métricas associadas, com a tabela fato `fato_filmes` armazenando as métricas quantitativas relacionadas aos filmes, como notas e popularidade, enquanto a tabela dimensão `dim_filme` armazena os atributos descritivos dos filmes como título e língua original.

O modelo segue com a seguinte estrutura:
- **Tabelas Dimensão**:
    - `dim_filme`: Contém informações descritivas sobre os filmes, como título e língua original.
    - `dim_artistas`: Contém informações sobre os atores, como nome e data de nascimento.
    - `dim_tempo`: Contém informações sobre datas, como ano, mês, dia, dia da semana e trimestre.
-  **Tabela Fato**:
    - `fato_filmes`: Contém métricas quantitativas relacionadas aos filmes, como notas e popularidade.
    - `fato_participacao`: Uma tabela fato sem fato, [baseada em um dos padrões de design de Kimball](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/factless-fact-table/), que serve para resolver a relação muitos-para-muitos entre filmes e atores, permitindo que um filme tenha múltiplos atores e um ator participe de múltiplos filmes.

Com isso foi necessário ajustar o AWS Glue Job para refletir essas mudanças no modelo dimensional, o novo script pode ser encontrado no diretório do desafio:
- [AWS Glue Job Script - Novo Refined Job](./novo_refined_job.py)

## Entrega 5 - Desenvolvimento do Dashboard no AWS QuickSight
1. Foi criado o dataset para o Amazon QuickSight através do AWS Athena, conectando-se ao bucket S3 onde os dados estão armazenados, e aproveitando do resultado do Crawler que foi criado no Glue para facilitar a importação dos dados.

2. Foi criado um novo dashboard no Amazon QuickSight, utilizando o dataset importado, com o seguinte relacionamento entre as tabelas:
    ![Relacionamento_Tabelas_QuickSight](../Evidencias/Relacionamento_Tabelas_QuickSight.png)

3. Foi iniciado o desenvolvimento do dashboard, que busca ser um comparativo entre os 5 atores selecionados, com foco em desenvolver as analises estipuladas na [Sprint 5](../../Sprint%205/Desafio/README.md):
    1. Ranking de atores com mais filmes.
    2. Ranking de popularidade dos filmes que os atores participaram.
    3. Ranking de notas dos filmes que os atores participaram.
    4. Correlação entre Popularidade e Nota por ator.
    5. Linha do Tempo Comparativa(Baseado em popularidade e nota).
    6. Budget médio por ator.
    7. Lucro médio por ator.

4. Para adicionar interatividade ao dashboard, foram criados controladores de filtro para permitir a seleção dos atores, intervalo de datas e orçamentos, possibilitando uma análise dinâmica dos dados, conforme ilustrado na imagem abaixo:

    ![Controladores_Filtro_QuickSight](../Evidencias/Controladores_Filtro_QuickSight.png)

5. Para dar contexto aos dados apresentados antes dos gráficos, foram implementados 7 KPIs (Key Performance Indicators) no topo do dashboard, fornecendo uma visão geral rápida das principais métricas relacionadas aos atores e seus filmes, conforme ilustrado na imagem abaixo:

    ![KPIs_QuickSight](../Evidencias/KPIs_QuickSight.png)


6. Foram criados os gráficos e análises conforme o estipulado, utilizando diferentes tipos de visualizações para melhor representar os dados, como gráficos de barras, gráficos de dispersão e gráficos de linhas, conforme ilustrado na imagem abaixo:

    ![Dashboard_QuickSight](../Evidencias/Dashboard_QuickSight.png)

    1. Ranking de Atores por Filmes (Gráfico de Barras).

            Esse gráfico mostra quais atores possuem mais filmes no dataset, essa análise é importante para entender quais atores costumam ser mais ativos na indústria cinematográfica, o que pode influenciar na sua contratação e impacto de um novo filme lançado.

    2. Ranking de Atores por Popularidade (Gráfico de Barras).

             Esse gráfico mostra a popularidade média dos filmes em que cada ator participou, ajudando a identificar quais atores estão associados a filmes mais populares, o que pode influenciar suas carreiras e escolhas de projetos futuros.

    3. Ranking de Atores por Nota (Gráfico de Barras).

            Esse gráfico apresenta a nota média dos filmes em que cada ator participou, isso é útil para avaliar a qualidade dos filmes associados a cada ator, o que pode impactar sua reputação e oportunidades na indústria cinematográfica, além de ser um indicativo da preferência do público e crítica em relação aos filmes estrelados por esses atores.

    4. Ranking de Atores por Orçamento (Gráfico de Barras).

            Esse gráfico exibe o orçamento médio dos filmes em que cada ator participou, fornecendo informações sobre o investimento financeiro associado aos projetos dos atores, isso pode refletir o custo de produção e a escala dos filmes em que eles atuam, e o custo para contratar esses atores.

    5. Ranking por ROI calculado (Gráfico de Barras).

            Esse gráfico mostra o Retorno sobre Investimento (ROI) médio dos filmes em que cada ator participou, ajudando a avaliar a eficiência financeira dos projetos associados a cada ator, isso é importante para entender o sucesso financeiro dos filmes em relação ao investimento feito, o que pode influenciar decisões futuras de produção e contratação através dessa extrapolação de dados.

    6. Correlação entre Popularidade e Nota por Ator (Gráfico de Dispersão).

            Esse gráfico de dispersão mostra a relação entre a popularidade e a nota média dos filmes em que cada ator participou, ajudando a identificar padrões ou tendências na percepção do público em relação aos filmes estrelados por esses atores, isso pode fornecer insights para encontrar um equilíbrio entre popularidade e qualidade na escolha de projetos futuros que envolvam esses atores.

    7. Popularidade ao Passar dos Anos (Gráfico de Linhas).

            Esse gráfico de linhas mostra a evolução da popularidade média dos filmes em que cada ator participou ao longo do tempo, ajudando a identificar tendências e mudanças na percepção do público em relação aos atores ao longo dos anos, isso pode fornecer insights sobre a carreira dos atores e como sua popularidade evoluiu com o tempo, atores com popularidade recenetemente crescente podem ser mais interessantes para novos projetos.

    8. Nota ao Passar dos Anos (Gráfico de Linhas).

            Esse gráfico de linhas mostra a evolução da nota média dos filmes em que cada ator participou ao longo do tempo, ajudando a identificar tendências e mudanças na qualidade dos filmes associados a esses atores ao longo dos anos, isso pode fornecer insights sobre a carreira dos atores e como a qualidade dos filmes em que atuam evoluiu com o tempo, atores com notas crescentes podem ser mais interessantes para novos projetos.


7. O dashboard foi salvo em formato PDF e disponibilizado no diretório do Desafio, acessível no seguinte link:

    - [Dashboard QuickSight - PDF](./Dashboard_QuickSight.pdf)

8. Pontos de melhoria que planejei implementar, porém não consegui concluir dentro do prazo:
    - Adicionar mais interatividade, como filtros para explorar dados em níveis mais detalhados.
    - Incluir mais KPIs que podem ser relevantes para contextualizar melhor o desempenho dos atores.
    - Melhorar o design visual do dashboard para torná-lo mais atraente ao usuário final.