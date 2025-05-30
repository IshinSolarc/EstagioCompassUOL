/*
CRIAR DIMENSÃO CLIENTES
*/
CREATE VIEW dim_cliente as 
	SELECT 
		DISTINCT idCliente,
		nomeCliente,
		cidadeCliente,
		estadoCliente,
		paisCliente
FROM tb_locacao
/*
 CRIAR DIMENSÃO VENDEDOR
*/
CREATE VIEW dim_vendedor as
	SELECT
		DISTINCT idVendedor,
		nomeVendedor,
		sexoVendedor,
		estadoVendedor
FROM tb_locacao
/*
 CRIAR DIMENSÃO COMBUSTIVEIS
*/
CREATE view dim_combustivel as
	SELECT
		DISTINCT idcombustivel,
		tipoCombustivel
FROM tb_locacao
/*
CRIAR DIMENSÃO CARROS
*/
CREATE VIEW dim_carro as
	SELECT
		DISTINCT idCarro,
		classiCarro,
		marcaCarro,
		modeloCarro,
		anoCarro,
		idcombustivel
FROM tb_locacao
/*
CRIAR FATO LOCAÇÃO
*/
CREATE VIEW fatoLocacao as
	SELECT
		idLocacao,
		idCliente,
		idCarro,
		kmCarro,
		idVendedor,
		dataLocacao,
		horaLocacao,
		dataEntrega,
		horaEntrega,
		qtdDiaria,
		vlrDiaria
FROM tb_locacao
/*
SELECTS

SELECT * FROM dim_cliente
SELECT * FROM dim_vendedor
SELECT * FROM dim_combustivel
SELECT * FROM dim_carro
SELECT * FROM fatoLocacao
*/
/*
DROPS

DROP VIEW dim_cliente
DROP VIEW dim_vendedor
DROP VIEW dim_combustivel
DROP VIEW dim_carro
DROP VIEW fatoLocacao
*/
