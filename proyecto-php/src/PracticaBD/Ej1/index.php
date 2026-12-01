<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">

</head>

<body>
    <h2>
        Base de datos <u>bIBLIOTECA</u><br>
        Tabla <u>LIBROS</u><br>
    </h2>

    <?php
    require_once 'conexion.php'; // conexión a la base de datos
    /** @var PDO $conexion */
    $consulta = $conexion->query("SELECT id, isbn, titulo, autor, categoria, anio, ejemplares, fecha_alta FROM libro");

    // Mensaje que llega desde alta, baja o modificar
    if (isset($_GET['msg'])) {
        echo "<p><b>" . $_GET['msg'] . "</b></p>";
    }
    ?>

    <p><a href="alta.php">Alta de cliente</a></p>

    <table border="1">
        <tr>
            <td><b>ID</b></td>
            <td><b>ISBN</b></td>
            <td><b>Título</b></td>
            <td><b>Autor</b></td>
            <td><b>Categoría</b></td>
            <td><b>Año</b></td>
            <td><b>Ejemplares</b></td>
            <td><b>Fecha Alta</b></td>
        </tr>
        <?php
        while ($libro = $consulta->fetchObject()) {
        ?>
            <tr>
                <td><?= $libro->id ?></td>
                <td><?= $libro->isbn ?></td>
                <td><?= $libro->titulo ?></td>
                <td><?= $libro->autor ?></td>
                <td><?= $libro->categoria ?></td>
                <td><?= $libro->anio ?></td>
                <td><?= $libro->ejemplares ?></td>
                <td><?= $libro->fecha_alta ?></td>
                <td>
                    <a href="modificar.php?id=<?= $libro->id ?>">Modificar</a>
                    <form action="baja.php" method="post" style="display:inline">
                        <input type="hidden" name="id" value="<?= $libro->id ?>">
                        <input type="submit" value="Borrar">
                    </form>
                </td>
            </tr>
        <?php
        }
        ?>
    </table>
    <br>
    
    <?php
         $consulta2 = $conexion->query("SELECT id, isbn, titulo, autor, categoria, anio, ejemplares, fecha_alta FROM libro ORDER BY fecha_alta DESC LIMIT 3");

    // Mensaje que llega desde alta, baja o modificar
    if (isset($_GET['msg'])) {
        echo "<p><b>" . $_GET['msg'] . "</b></p>";
    }
    ?>

    <table border="1">
        <tr>
            <td><b>ID</b></td>
            <td><b>ISBN</b></td>
            <td><b>Título</b></td>
            <td><b>Autor</b></td>
            <td><b>Categoría</b></td>
            <td><b>Año</b></td>
            <td><b>Ejemplares</b></td>
            <td><b>Fecha Alta</b></td>
        </tr>
        <?php
        while ($libro = $consulta2->fetchObject()) {
        ?>
            <tr>
                <td><?= $libro->id ?></td>
                <td><?= $libro->isbn ?></td>
                <td><?= $libro->titulo ?></td>
                <td><?= $libro->autor ?></td>
                <td><?= $libro->categoria ?></td>
                <td><?= $libro->anio ?></td>
                <td><?= $libro->ejemplares ?></td>
                <td><?= $libro->fecha_alta ?></td>
            </tr>
        <?php
        }
        ?>
    </table>
    <br>
    Número de libros: <?= $consulta->rowCount() ?>
    <?php $conexion = null; // cerramos la conexión a la BD 
    ?>
</body>

</html>