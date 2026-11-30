<?php
require_once '../Modelo/articulo.php';

if(isset($_GET['id'])) {
    $articulo = new Articulo((int) $_GET['id']);
    $articulo->delete();
}
header("Location: ../Controlador/index.php");
?>