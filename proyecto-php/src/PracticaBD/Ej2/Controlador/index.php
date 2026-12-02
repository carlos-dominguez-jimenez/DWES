<?php
require_once '../Modelo/alumno.php';

$data['nombre'] = "Mi Escuela";
$data['alumnos'] = Persona::getAlumnos();

include '../Vista/index_view.php';