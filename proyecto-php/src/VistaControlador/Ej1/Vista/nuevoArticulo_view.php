<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="../Vista/css/style.css">
</head>

<body>
    <header>
        <h1><?= htmlspecialchars($data['titulo']) ?></h1>
        <a class="boton" href="../Controlador/index.php">Volver</a>
    </header>

    <main>
        <form action="../Controlador/insertarArticulo.php" method="post">
            <label for="titulo">Título</label>
            <input type="text" id="titulo" name="titulo" maxlength="150" required>

            <label for="contenido">Contenido</label>
            <textarea id="contenido" name="contenido" rows="8" required></textarea>

            <input type="submit" value="Publicar">
        </form>
    </main>

    <footer>
        <p>&copy; <?= date('Y') ?> Mi Blog - Hecho con PHP y MVC</p>
    </footer>
</body>

</html>