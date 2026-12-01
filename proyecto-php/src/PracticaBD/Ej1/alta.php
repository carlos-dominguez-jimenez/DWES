<?php
require_once 'conexion.php';
/** @var PDO $conexion */

$mensaje = "";

if (isset($_POST['isbn'])) {
    $consulta = $conexion->prepare("SELECT id FROM libro WHERE id = ?");
    $consulta->execute([$_POST['isbn']]);

    if ($consulta->rowCount() > 0) {
        $mensaje = "Ya existe un libro con isbn: " . $_POST['dni'];
    } else {
        $insercion = $conexion->prepare("INSERT INTO libro (isbn, titulo, autor, categoria, anio, ejemplares, fecha_alta) VALUES (?, ?, ?, ?, ?, ?, NOW())");
        $insercion ->execute([$_POST['isbn'], $_POST['titulo'], $_POST['autor'], $_POST['categoria'], $_POST['anio'], $_POST['ejemplares']]);
        header("Location: index.php?msg=Libro dado de alta correctamente");
        exit;
    }
}
?>

<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Alta de libros</title>
</head>

<body>
    <h2>Base de datos <u>biblioteca</u> - Alta de libros</h2>

    <?php if ($mensaje != "") { ?>
        <p><b><?= htmlspecialchars($mensaje) ?></b></p>
    <?php } ?>

    <form action="alta.php" method="post">
        ISBN <input type="text" name="isbn" maxlength="13" required><br>
        Título <input type="text" name="titulo" required><br>
        Autor <input type="text" name="autor" required><br>
        Categoría <input type="text" name="categoria" required><br>
        Año <input type="number" name="anio" required><br>
        Ejemplares <input type="number" name="ejemplares" min="1" required><br>
        <input type="submit" value="Enviar">
    </form>

    <p><a href="index.php">Volver al listado</a></p>
</body>
</html>