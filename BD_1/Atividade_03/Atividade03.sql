
CREATE DATABASE sistema_bancario;
USE sistema_bancario;

CREATE TABLE AGENCIA (
    nome_agencia VARCHAR(100) PRIMARY KEY,
    cidade VARCHAR(100) NOT NULL
);

CREATE TABLE CLIENTE (
    codigo_cliente INT PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    endereco VARCHAR(255) NOT NULL
);

CREATE TABLE CONTA (
    numero_conta INT PRIMARY KEY,
    saldo DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    data_ultimo_acesso DATETIME NOT NULL,
    nome_agencia VARCHAR(100) NOT NULL,
    CONSTRAINT fk_conta_agencia FOREIGN KEY (nome_agencia) 
        REFERENCES AGENCIA(nome_agencia)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE CLIENTE_CONTA (
    codigo_cliente INT,
    numero_conta INT,
    PRIMARY KEY (codigo_cliente, numero_conta),
    CONSTRAINT fk_cc_cliente FOREIGN KEY (codigo_cliente) 
        REFERENCES CLIENTE(codigo_cliente)
        ON DELETE CASCADE,
    CONSTRAINT fk_cc_conta FOREIGN KEY (numero_conta) 
        REFERENCES CONTA(numero_conta)
        ON DELETE CASCADE
);

CREATE TABLE CONTA_POUPANCA (
    numero_conta INT PRIMARY KEY,
    taxa_juros DECIMAL(5,4) NOT NULL,
    CONSTRAINT fk_poupanca_conta FOREIGN KEY (numero_conta) 
        REFERENCES CONTA(numero_conta)
        ON DELETE CASCADE
);

CREATE TABLE CONTA_CORRENTE (
    numero_conta INT PRIMARY KEY,
    CONSTRAINT fk_corrente_conta FOREIGN KEY (numero_conta) 
        REFERENCES CONTA(numero_conta)
        ON DELETE CASCADE
);

CREATE TABLE SAQUE (
    id_saque INT AUTO_INCREMENT PRIMARY KEY,
    numero_conta INT NOT NULL,
    valor DECIMAL(10,2) NOT NULL,
    data_hora_saque DATETIME NOT NULL,
    CONSTRAINT fk_saque_conta_corrente FOREIGN KEY (numero_conta) 
        REFERENCES CONTA_CORRENTE(numero_conta)
        ON DELETE CASCADE
);