CREATE DATABASE gestor_hobby;
USE gestor_hobby;

CREATE TABLE tb_usuarios (
	login VARCHAR(20) NOT NULL PRIMARY KEY,
    senha VARCHAR(255) NOT NULL
);

CREATE TABLE tb_projetos (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    nome_kit VARCHAR(100) NOT NULL,
    escala VARCHAR(20),
    status VARCHAR(30)
);

CREATE TABLE tb_logs (
    id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
    projeto_id INT NOT NULL,
    horas DECIMAL(5,2) NOT NULL,

    FOREIGN KEY (projeto_id)
    REFERENCES tb_projetos(id)
);
