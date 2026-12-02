<?php
require_once '../Modelo/alumno.php';

if(isset($_GET['id'])) {
    $alumno = new Persona((int) $_GET['id']);
    $alumno->delete();
}
header("Location: ../Controlador/index.php");
?>