<?php
require_once '../Modelo/articulo.php';

$titulo = trim($_POST['titulo'] ?? "");
$contenido = trim($_POST['contenido'] ?? "");

if ($titulo !== "" && $contenido !== "") {
    //La fecha se toma del sistema al grabar
    $fecha = date('Y-m-d H:i:s');
    $articulo = new Articulo(0, $titulo, $fecha, $contenido);
    $articulo->insertar();
}

header("Location: ../Controlador/index.php");
?>