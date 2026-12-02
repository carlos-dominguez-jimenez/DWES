<?php
require_once '../Modelo/alumno.php';

$nombre = trim($_POST['nombre'] ?? "");
$apellidos = trim($_POST['apellidos'] ?? "");
$email = trim($_POST['email'] ?? "");

if ($nombre !== "" && $apellidos !== "" && $email !== "") {
    $alumno = new Persona(0, $nombre, $apellidos, $email);
    $alumno->insertar();
}

header("Location: ../Controlador/index.php");
?>