<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">

</head>

<body>
    <header>
        <h1><?= htmlspecialchars($data['nombre']) ?></h1>
        <a class="boton" href="../Controlador/nuevoAlumno.php">Nuevo alumno</a>
    </header>

    <main>
        <?php if (count($data['alumnos']) == 0) { ?>
            <p>Todavía no hay alumnos</p>
        <?php } ?>
        <?php foreach ($data['alumnos'] as $alumno) { ?>
            <article>
                <h2><?= htmlspecialchars($alumno->getNombre()) ?></h2>
                <p <?=  htmlspecialchars($alumno->getApellidos()) ?>></p>
                <p><?= nl2br(htmlspecialchars($alumno->getEmail())) ?></p>
                <a class="borrar" href="../Controlador/borrarAlumno.php?id=<?= $alumno->getId() ?>"
                    onclick="return confirm('¿Borrar este artículo?')">Borrar</a>
                <a href="../Controlador/actualizaAlumno.php?id=<?= $alumno->getId() ?>">Modificar</a>
            </article>
        <?php } ?>
    </main>

    <footer>
        <p>&copy;Mi Escuela - Hecho con PHP y MVC</p>
    </footer>
</body>

</html>