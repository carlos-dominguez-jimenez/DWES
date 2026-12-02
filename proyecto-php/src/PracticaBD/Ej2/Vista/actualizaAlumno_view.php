<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Modificar alumno</title>
</head>
<body>
    <h1>Modificar alumno</h1>
    <a href="../Controlador/index.php">Volver</a>

    <form action="../Controlador/updateAlumno.php" method="post">
        <input type="hidden" name="id" value="<?= $data['alumno']->getId() ?>">

        <label for="nombre">Nombre</label>
        <input type="text" id="nombre" name="nombre" maxlength="50"
               value="<?= htmlspecialchars($data['alumno']->getNombre()) ?>" required>

        <label for="apellidos">Apellidos</label>
        <input type="text" id="apellidos" name="apellidos" maxlength="100"
               value="<?= htmlspecialchars($data['alumno']->getApellidos()) ?>" required>

        <label for="email">Email</label>
        <input type="email" id="email" name="email" maxlength="100"
               value="<?= htmlspecialchars($data['alumno']->getEmail()) ?>" required>

        <input type="submit" value="Guardar cambios">
    </form>
</body>
</html>