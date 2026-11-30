<?php
require_once '../Modelo/articulo.php';

$data['titulo'] = "Mi Blog";
$data['articulos'] = Articulo::getArticulos();

include '../Vista/index_view.php';
