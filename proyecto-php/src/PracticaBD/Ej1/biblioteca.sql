CREATE DATABASE IF NOT EXISTS biblioteca CHARACTER SET utf8 COLLATE utf8_general_ci;
USE biblioteca;

CREATE TABLE IF NOT EXISTS libro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    isbn VARCHAR(10) UNIQUE,
    titulo VARCHAR (25),
    categoria VARCHAR (100),
    anio INT (4),
    ejemplares INT,
    fecha_alta DATETIME
)