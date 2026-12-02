<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <link rel="stylesheet" href="../Vista/css/style.css">
</head>

<body>
    <header>
        <h1><?= htmlspecialchars($data['nombre']) ?></h1>
        <a class="boton" href="../Controlador/index.php">Volver</a>
    </header>

    <main>
        <form action="../Controlador/insertarAlumno.php" method="post">
            <label for="nombre">Nombre</label>
            <input type="text" id="nombre" name="nombre" maxlength="150" required>

            <label for="apellidos">Apellidos</label>
            <input type="text" id="apellidos" name="apellidos" maxlength="50" required>

            <label for="email">Email</label>
            <input type="text" id="email" name="email" maxlength="80" required>

            <input type="submit" value="Publicar">
        </form>
    </main>

    <footer>
        <p>&copy; Mi Escuela - Hecho con PHP y MVC</p>
    </footer>
</body>

</html>