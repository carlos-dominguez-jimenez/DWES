<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">

</head>

<body>
    <header>
        <h1><?= htmlspecialchars($data['titulo']) ?></h1>
        <a class="boton" href="../Controlador/nuevoArticulo.php">Nuevo artículo</a>
    </header>

    <main>
        <?php if (count($data['articulos']) == 0) { ?>
            <p>Todavía no hay artículos</p>
        <?php } ?>
        <?php foreach ($data['articulos'] as $articulo) { ?>
            <article>
                <h2><?= htmlspecialchars($articulo->getTitulo()) ?></h2>
                <p class="fecha"><?= date('d/m/Y H:i', strtotime($articulo->getFecha())) ?></p>
                <p><?= nl2br(htmlspecialchars($articulo->getContenido())) ?></p>
                <a class="borrar" href="../Controlador/borrarArticulo.php?id=<?= $articulo->getId() ?>"
                    onclick="return confirm('¿Borrar este artículo?')">Borrar</a>
            </article>
        <?php } ?>
    </main>

    <footer>
        <p>&copy; <?= date('Y') ?> Mi Blog - Hecho con PHP y MVC</p>
    </footer>
</body>

</html>