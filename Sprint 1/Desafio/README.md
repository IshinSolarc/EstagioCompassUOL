# Etapas
### Etapa 1 -  Normalização em um Modelo Relacional
1. Após fazer o download do arquivo do banco de dados, eu fiz diversas consultas para entender a estrutura do banco de dados e os dados contidos nele.

2. Em seguida eu julguei quais dados poderiam ser separados em tabelas diferentes, para que ocorra a normalização.

3. Eu criei as tabelas necessárias para a normalização, utilizando o comando `CREATE TABLE` do SQL para criar as tabelas e definir os tipos de dados de cada coluna. As tabelas criadas foram:

   - **combustivel**: Contém informações sobre os combustíveis, como id, tipo.
   - **carro**: Contém informações sobre os carros, como id, marca, modelo, classificação, ano, km, idCombustivel.
   - **cliente**: Contém informações sobre os clientes, como id, nome, cidade, estado, país.
   - **vendedor**: Contém informações sobre os vendedores, como id, nome, sexo e estado.
   - **locacao**: Contém informações sobre as locações, como id, id do carro, id do cliente, id do vendedor, data de locação, horario de locação, data da entrega, horário da entrega, quantidade de dias, valor diario.

   Um exemplo de código SQL utilizado para criar uma das tabelas foi:

   ```sql
    CREATE TABLE combustivel (
    idCombustivel INT PRIMARY KEY,
    tipoCombustivel VARCHAR
    )
    ```
    Onde é criado a tabela combustivel, com a coluna idCombustivel como chave primária e tipoCombustivel como uma coluna de texto.

4. Após criar as tabelas, eu percebi que poderiam ocorrer duplicações de ids dos carros ao colocar carroKm como uma coluna da tabela carro, já que o atributo era diferente toda vez que o mesmo carro passa pelo evento de locação, então eu decidi realocar o carroKm para a tabela de locação, já que é um dado que muda a cada locação, assim cada locação tem seu registro de quilometragem do carro, prevenindo duplicações de dados na tabela carro, toda vez que o evento ocorre.

    O código SQL resultante para a criação de todas as tabelas poder ser encontrado no arquivo [ModeloRelacional.sql](./ModeloRelacional.sql)


5. Após separar onde cada dado deveria estar, fiz a criação do diagrama do banco de dados direto no DBeaver, cumprindo os objetivos de documentação e normalização, porém com a tabela carro apenas na 1FN, já que ainda ocorre repetições de marcas e modelos de carros.

    A seguir a evidência do diagrama relacional criado:
![Diagrama ER](../Evidencias/DiagramaRelacional.png)

### Etapa 2 - Criação de um Modelo Dimensional
1. Após criar o modelo relacional, eu analisei quais tabelas poderiam ser utilizadas para criar um modelo dimensional.
2. Eu decidi separar seguindo o modelo dimensional Star Schema, de forma similar ao modelo relacional, criando views assim como foi instruído no vídeo feito pelo instrutor.
3. As views de dimensão criadas foram:
   - **dim_cliente**: Contém informações sobre os clientes, como id, nome, cidade, estado e país.
   - **dim_vendedor**: Contém informações sobre os vendedores, como id, nome, sexo e estado.
   - **dim_combustivel**: Contém informações sobre os combustíveis, como id e tipo.
   - **dim_carro**: Contém informações sobre os carros, como id, marca, modelo, classificação, ano, km e idCombustivel.
4. A view de fato criada foi:
    - **fatoLocacao**: Contém informações sobre as locações, como id, id do cliente, id do vendedor, id do carro, carroKm, data de locação, horario de locação, data da entrega, horário da entrega, quantidade de dias e valor diario.
5. Um exemplo de código SQL utilizado para criar uma das views de dimensão foi:

   ```sql
   CREATE VIEW dim_carro as
	SELECT
		DISTINCT idCarro,
		classiCarro,
		marcaCarro,
		modeloCarro,
		anoCarro,
		idcombustivel
    FROM tb_locacao
   ```
    Onde é criada a view dim_carro, selecionando os dados distintos de idCarro, classiCarro, marcaCarro, modeloCarro, anoCarro e idcombustivel da tabela fornecida tb_locacao.

    O código SQL resultante para a criação de todas as views pode ser encontrado no arquivo [ModeloDimensional.sql](./ModeloDimensional.sql).
 
6. Como não foi possível criar o diagrama para o modelo dimensional diretamente no DBeaver, eu criei o diagrama utilizando o site *Diagram.net*. A seguir a evidência do diagrama dimensional criado:
![Diagrama Dimensional](../Evidencias/DiagramaDimensional.png)

# Outras Evidências
**Consulta Dimensão Cliente:**

![Consulta dim_cliente](../Evidencias/ConsultaDimCliente.png)

**Consulta Dimensão Vendedor:**

![Consulta dim_vendedor](../Evidencias/ConsultaDimVendedor.png)

**Consulta Dimensão Combustível:**

![Consulta dim_combustivel](../Evidencias/ConsultaDimCombustivel.png)

**Consulta Dimensão Carro:**

![Consulta dim_carro](../Evidencias/ConsultaDimCarro.png)

**Consulta Fato Locação:**

![Consulta fato_locacao](../Evidencias/ConsultaFatoLocacao.png)
