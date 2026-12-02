<?php
require_once '../Modelo/alumno.php';

$id = (int) $_POST['id'];
$nombre = trim($_POST['nombre'] ?? "");
$apellidos = trim($_POST['apellidos'] ?? "");
$email = trim($_POST['email'] ?? "");

if ($nombre !== "" && $apellidos !== "" && $email !== "") {
    $alumno = new Persona($id, $nombre, $apellidos, $email);
    $alumno->update();
}

header("Location: ../Controlador/index.php");
?>