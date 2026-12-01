<?php
require_once 'conexion.php';
/** @var PDO $conexion */

// Si se ha enviado el fdormulario hacemos el update
if (isset($_POST['id'])) {
    $actualiza = $conexion->prepare("UPDATE libro SET titulo = ?, autor = ?, categoria = ?, anio = ?, ejemplares = ? WHERE id = ?");
    $actualiza->execute([$_POST['titulo'], $_POST['autor'], $_POST['categoria'], $_POST['anio'], $_POST['ejemplares'], $_POST['id']]);
    header("Location: index.php?msg=Libro modificado correctamente");
    exit;
}

//Si no, cargamos los datos del cliente 
if (!isset($_GET['id'])) {
    header("Location: index.php");
    exit;
}

$consulta = $conexion->prepare("SELECT id, isbn, titulo, autor, categoria, anio, ejemplares FROM libro WHERE id = ?");
$consulta->execute([$_GET['id']]);
$libro = $consulta->fetchObject();
?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Modificar libro</title>
</head>

<body>
    <h2>Base de datos <u>Biblioteca</u> - Modificar libro</h2>

    <?php if (!$libro) { ?>
        <p>No existe ningún libro con ese id.</p>
    <?php } else { ?>
        <form action="modificar.php" method="post">
            ID <b><?= $libro->id ?></b>
            <input type="hidden" name="id" value="<?= $libro->id ?>"><br><br>
            ISBN <<b><?= $libro->isbn ?></b><br><br>
            Título <input type="text" name="titulo" value="<?= $libro->titulo ?>" required><br><br>
            Autor <input type="text" name="autor" value="<?= $libro->autor ?>"><br><br>
            Categoría <input type="text" name="categoria" value="<?= $libro->categoria ?>"><br><br>
            Año <input type="text" name="anio" value="<?= $libro->anio ?>"><br><br>
            Ejemplares <input type="text" name="ejemplares" value="<?= $libro->ejemplares ?>"><br><br>
            Fecha alta <input type="text" name="fecha_alta" value="<?= $libro->fecha_alta ?>"><br><br> 
            <input type="submit" value="Guardar cambios">
        </form>
    <?php } ?>

    <p><a href="index.php">Volver al listado</a></p>
</body>

</html>