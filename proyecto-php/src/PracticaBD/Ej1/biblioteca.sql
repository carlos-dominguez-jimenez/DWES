CREATE DATABASE IF NOT EXISTS biblioteca CHARACTER SET utf8 COLLATE utf8_general_ci;
USE biblioteca;

CREATE TABLE IF NOT EXISTS libro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    isbn VARCHAR(13) UNIQUE NOT NULL,
    titulo VARCHAR (25) NOT NULL,
    autor VARCHAR (100) NOT NULL,
    categoria VARCHAR (100) NOT NULL,
    anio INT (4) NOT NULL,
    ejemplares INT NOT NULL,
    fecha_alta DATETIME NOT NULL
);

INSERT INTO libro (isbn, titulo, autor, categoria, anio, ejemplares, fecha_alta) VALUES
('123456789', 'Las margaritas', 'Pepe', 'Romance', 2002, 5, NOW());
