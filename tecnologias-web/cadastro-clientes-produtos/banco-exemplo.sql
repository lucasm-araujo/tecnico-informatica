CREATE DATABASE cadastro_exemplo CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE cadastro_exemplo;

CREATE TABLE cliente (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    email VARCHAR(160) NOT NULL,
    datanasc DATE NOT NULL
);

CREATE TABLE produto (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    modelo VARCHAR(120) NOT NULL,
    marca VARCHAR(120) NOT NULL,
    ano SMALLINT UNSIGNED NOT NULL
);

-- Dados inteiramente fictícios para demonstração local.
INSERT INTO cliente (nome, email, datanasc)
VALUES ('Ana Exemplo', 'ana@example.test', '2000-01-15');

INSERT INTO produto (modelo, marca, ano)
VALUES ('Modelo Exemplo', 'Marca Exemplo', 2024);
