<?php
require_once '../Modelo/alumno.php';

$data['alumno'] = Persona::selectById($_GET['id']);

include '../Vista/actualizaAlumno_view.php';
?>