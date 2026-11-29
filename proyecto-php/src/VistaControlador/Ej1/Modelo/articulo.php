<?php
require_once 'blogDB.php';

class Articulo {
    private $id;
    private $titulo;
    private $fecha;
    private $contenido;

    function __construct($id=0, $titulo="", $fecha="", $contenido="") {
        $this->id = $id;
        $this->titulo = $titulo;
        $this->fecha = $fecha;
        $this->contenido = $contenido;
    }

    public function getId()  {return $this->id; }
    public function getTitulo() { return $this->titulo; }
    public function getFecha() { return $this->fecha; }
    public function getContenido() { return $this->contenido; }

    public function setId($id) { $this->id = $id; }
    public function setTitulo($titulo) { $this->titulo = $titulo; }
    public function setFecha($fecha) { $this->fecha = $fecha; }
    public function setContenido($contenido) { $this->contenido = $contenido; }

    //Inserta el articulo en la BD
    public function insertar() {
        $conexion = blogDB::conexion();
        $insercion = $conexion->prepare("INSERT INTO articulo (titulo, fecha, contenido) VALUES (?, ?, ?)");
        $insercion->execute([$this->titulo, $this->fecha, $this->contenido]);
        $conexion = null;
    }

    //Borrar de la BD artículo
    public function delete() {
        $conexion = blogDB::conexion();
        $borrado = $conexion->prepare("DELETE FROM articulo WHERE id = ?");
        $borrado->execute([$this->id]);
        $conexion = null;
    }

    // Devuelve un array con todos los artículos
    public static function getArticulos() {
        $conexion = blogDB::conexion();
        $seleccion = "SELECT id, titulo, fecha, contenido FROM articulo ORDER BY fecha DESC, id DESC";
        $consulta = $conexion->query($seleccion);
        $articulos = [];
        while ($registro = $consulta->fetchObject()) {
            $articulos[] = new Articulo($registro->id, $registro->titulo, $registro->fecha, $registro->contenido);
        }
        $conexion = null;
        return $articulos;
    }
}   
?>