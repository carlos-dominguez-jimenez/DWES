<?php
require_once 'conexion.php';
/** @var PDO $conexion */

// Realizamos el DELETE del cliente con ese DNI
if (isset($_POST['id'])) {
    $borrado = $conexion ->prepare("DELETE FROM libro WHERE id = ?");
    $borrado->execute([$_POST['id']]);
    header("Location: index.php?msg=Libro borrado correctamente");
} else {
    header("Location: index.php");
}
exit;
?>