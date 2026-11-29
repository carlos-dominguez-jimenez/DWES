CREATE DATABASE IF NOT EXISTS Blog CHARACTER SET utf8mb4;
use Blog;

CREATE TABLE IF NOT EXISTS articulo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    fecha DATETIME NOT NULL,
    contenido TEXT NOT NULL
);

INSERT INTO articulo (titulo, fecha, contenido) VALUES
('Bienvenido', NOW(), 'Este es el Primero'),
('MVC', NOW(), 'Modelo, Vista, Controlador');