CREATE DATABASE IF NOT EXISTS escuela CHARACTER SET utf8mb4;
use escuela;

CREATE TABLE IF NOT EXISTS alumno (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    apellidos VARCHAR (80) NOT NULL,
    email VARCHAR (80) NOT NULL
);

INSERT INTO alumno (nombre, apellidos, email) VALUES
('Raul', 'Vega', 'raul@gmail.com'),
('Pepe', 'Pérez', 'Pepe@gmail.com'),
('Yeray', 'Ruiz', 'yeray@gmail.com');