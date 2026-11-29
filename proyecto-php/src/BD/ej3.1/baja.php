<?php
require_once 'conexion.php';
/** @var PDO $conexion */

if (isset($_POST['codigo'])) {
    $codigo = $_POST['codigo'];

    //Comprobamos que el artícula no exista
    $consulta = $conexion->prepare("SELECT codigo FROM articulo WHERE codigo = ?");
    $consulta->execute([$codigo]);

    if ($consulta->rowCount() == 0) {
        $conexion = null;
        header("Location: index.php?error=" . urlencode("El artículo con código $codigo ya existe"));
        exit;
    }

    $borrado = $conexion->prepare("DELETE FROM articulo WHERE codigo = ?");
    $borrado->execute([$_POST['codigo']]);
    $conexion = null;
    header("Location: index.php?msg=" . urlencode("Artículo " . $_POST['codigo'] . " eliminado correctamente."));
} else {
    header("Location: index.php");
}
exit;
?>