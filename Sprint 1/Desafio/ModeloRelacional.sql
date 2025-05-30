/*
CRIAR CLIENTE
*/
CREATE TABLE cliente (
    idCliente INT PRIMARY KEY,
    nomeCliente VARCHAR,
    cidadeCliente VARCHAR,
    estadoCliente VARCHAR,
    paisCliente VARCHAR
)
/*
CRIAR COMBUSTIVEL
*/
CREATE TABLE combustivel (
    idCombustivel INT PRIMARY KEY,
    tipoCombustivel VARCHAR
)
/*
CRIAR CARRO
*/
CREATE TABLE carro (
    idCarro INT PRIMARY KEY,
    classiCarro VARCHAR,
    marcaCarro VARCHAR,
    modeloCarro VARCHAR,
    anoCarro INT,
    idCombustivel INT,
    FOREIGN KEY (idCombustivel) REFERENCES combustivel(idCombustivel)
)
/*
CRIAR VENDEDOR
*/
CREATE TABLE vendedor (
    idVendedor INT PRIMARY KEY,
    nomeVendedor VARCHAR,
    sexoVendedor SMALLINT,
    estadoVendedor VARCHAR
)
/*
CRIAR LOCACAO
*/
CREATE TABLE locacao (
    idLocacao INT PRIMARY KEY,
    idCliente INT,
    idCarro INT,
    kmCarro INT,
    idVendedor INT,
    dataLocacao DATETIME,
    horaLocacao TIME,
    dataEntrega DATE,
    horaEntrega TIME,
    qtdDiaria INT,
    vlrDiaria DECIMAL,
    FOREIGN KEY (idCliente) REFERENCES cliente(idCliente),
    FOREIGN KEY (idCarro) REFERENCES carro(idCarro),
    FOREIGN KEY (idVendedor) REFERENCES vendedor(idVendedor)
)