
CREATE DATABASE biblioteca;

USE  biblioteca;

CREATE TABLE Autor (
 Codigo_Autor INT PRIMARY KEY AUTO_INCREMENT,
 Nome VARCHAR(100) NOT NULL,
 Nacionalidade VARCHAR(50)
);

CREATE TABLE Livro (
    Codigo_Livro INT AUTO_INCREMENT PRIMARY KEY,
    Titulo VARCHAR(150) NOT NULL,
    Ano_Publicacao INT,
    Codigo_Autor INT NOT NULL,
    FOREIGN KEY (Codigo_Autor) REFERENCES Autor(Codigo_Autor)
);

CREATE TABLE Usuario (
    Codigo_Usuario INT AUTO_INCREMENT PRIMARY KEY,
    Nome VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    Telefone VARCHAR(20)
);

INSERT INTO Autor (Nome, Nacionalidade) VALUES
('Jorge Amado', 'Brasileira'),
('Clarice Lispector', 'Brasileira'),
('George Orwell', 'Britanica'),
('J.K. Rowling', 'Britanica'),
('Gabriel Garcia Marquez', 'Colombiana');

INSERT INTO Livro (Codigo_Livro, Titulo, Ano_Publicacao, Codigo_Autor) VALUES
(1, 'Capitaes da Areia', 1937, 1),
(2, 'Gabriela Cravo e Canela', 1958, 1),
(3, 'A Hora da Estrela', 1977, 2),
(4, '1984', 1949, 3),
(5, 'A Revolucao dos Bichos', 1945, 3),
(6, 'Harry Potter e a Pedra Filosofal', 1997, 4),
(7, 'Cem Anos de Solidao', 1967, 5),
(8, 'O Amor nos Tempos do Colera', 1985, 5);

INSERT INTO Usuario (Nome, Email, Telefone) VALUES
('Ana Souza', 'ana@email.com', '85999990001'),
('Bruno Lima', 'bruno@email.com', '85999990002'),
('Carla Dias', 'carla@email.com', '85999990003'),
('Diego Alves', 'diego@email.com', '85999990004'),
('Elisa Costa', 'elisa@email.com', '85999990005'),
('Fabio Rocha', 'fabio@email.com', '85999990006');