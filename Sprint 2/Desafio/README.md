# Etapas
### Etapa 1 -  Importação das bibilotecas Pandas e Matplotlib
1. Nessa etapa realizei a importação das bibliotecas Pandas e Matplotlib.

2. Em seguida foi realizada a importação do arquivo CSV "googleplaystore.csv" utilizando a função `read_csv` do Pandas em que foi atribuído o nome `df`.

![Etapa 1](../Evidencias/Etapa1.png)

### Etapa 2 - Desenvolvimento do desafio
##
1. Começamos a primeira parte da etapa 2 dropando as colunas duplicadas utilizando o método `drop_duplicates()` do Pandas, com o parâmetro `keep='last'` para manter a última ocorrência de cada duplicata.
![Etapa 2-1](../Evidencias/Etapa21.png)
##
2. A segunda parte da etapa foi iniciada fazendo uma copia do dataframe `df` para o dataframe `df_top5` utilizando o método `copy()`.

    Em seguida, foi feita a troca de caracteres que poderiam causar problemas, sendo eles as virgulas, e os +, utilizando o método `replace()` com o regex `[+,]` para substituir esses caracteres por nada.
    Após isso, foi utilizado o método `astype()` para converter a coluna `Installs` para o tipo numérico `int`.
    Com isso, foi setado o índice do dataframe `df_top5` para a coluna `App` utilizando o método `set_index()`, junto do do metodo `sort_values()` para ordenar o dataframe de forma decrescente pela coluna `Installs`, e utilizando o método `head()` para pegar os 5 primeiros valores do dataframe.
    E por fim, utilizando o plot no dataframe `df_top5` para gerar o gráfico de barras na horizontal, com o título "Top 5 Apps por número de instalação", e os eixos x e y definidos como "Installs" e "App", respectivamente, e então exibindo o gráfico com o método `show()`.
![Etapa 2-2](../Evidencias/Etapa22.png)
##
3. Iniciamos a terceira parte fazendo novamente uma cópia do dataframe `df`, porém dropando as linhas que possuem valores indefinidos na coluna `Category` utilizando o método `dropna()`.
    Em seguida, obtemos a frequência de cada categoria utilizando o método `value_counts()`.
    Com isso, criamos o gráfico de pizza utilizando o método `plot.pie()` do Pandas, definindo o título como "Frequencia de categorias nos apps", e os rótulos como as categorias obtidas anteriormente, e então exibindo o gráfico com o método `show()`.
![Etapa 2-3](../Evidencias/Etapa23.png)
##
4. A quarta parte da etapa foi iniciada fazendo uma cópia do dataframe `df`, porém droppando qualquer linha que possuir algum valor indefinido, e obtendo apenas as colunas `App` e `Price`.
    Em seguida, foi utilizado o método `replace()` para substituir o símbolo de dólar `$` por nada, e então convertendo a coluna `Price` para o tipo numérico `float` utilizando o método `astype()`.
    Em seguida, foi utilizado o método `sort_values()` para ordenar o dataframe de forma decrescente pela coluna `Price`, e então utilizando o método `head()` para pegar o top 1 app mais caro e armazenando na variável `mais_caro`.
    E então imprimindo a série `mais_caro`.
![Etapa 2-4](../Evidencias/Etapa24.png)
##
5. Na quinta parte da etapa, iniciei com a filtragem apenas da coluna `Content Rating`, e então obti o número de apps com o rating `Mature 17+` utilizando o método `value_counts()`, em seguida foi impresso o resultado.
![Etapa 2-5](../Evidencias/Etapa25.png)
##
6. Na sexta parte da etapa, iniciei com um dropNA em todas as colunas do dataframe `df`, e então filtrei apenas as colunas `App`, `reviews`, em seguida converti a coluna `reviews` para o tipo numérico `int` utilizando o método `astype()`, por fim, foi utilizado o método `sort_values()` para ordenar o dataframe de forma decrescente pela coluna `reviews`, e então utilizando o método `head()` para pegar os top 10 apps com mais reviews.
![Etapa 2-6](../Evidencias/Etapa26.png)
##
7. Nessa setima parte da etapa, escolhi como objetivo os dados:
   - Top 5 aplicativos com maior venda em dolar(estimado por intalações * preço)
   - Top 1 aplicativo grátis em instalações(Filtrado por ser grátis, e maior numero de instalações)

   No primeiro dado, com execução similar as etapas anteriores fiz a filtragem de dados e criei uma nova coluna com o nome `Vendas` que é o resultado da multiplicação entre as colunas `Installs` e `Price`, que recebe os resultados no tipo `float`, derivado da conversão da coluna `Price` para o tipo numérico `float` utilizando o método `astype()`.
   Em seguida, foi utilizado o método `sort_values()` para ordenar o dataframe de forma decrescente pela coluna `Vendas`, e então utilizando o método `head()` para pegar os 5 primeiros valores do dataframe.

   No segundo dado, foi feito uma filtragem que apenas seleciona aplicativos do tipo `Free`, e então foi utilizado o método `sort_values()` para ordenar o dataframe de forma decrescente pela coluna `Installs`, e então utilizando o método `head()` para pegar o top 1 app mais instalado.

![Etapa 2-7](../Evidencias/Etapa27.png)
##
8. Na oitava parte da etapa, ambos os dados obtidos na etapa anterior foram plotados em gráficos de barras horizontais, o primeiro gráfico com o título "Maiores valores em vendas", e o segundo gráfico com o título "Top aplicativo grátis com mais instalações", de forma similar as etapas anteriores, e então exibindo os gráficos com o método `show()`.
![Etapa 2-8](../Evidencias/Etapa28.png)
