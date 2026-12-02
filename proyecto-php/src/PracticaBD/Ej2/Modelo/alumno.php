<?php
require_once 'escuelaDB.php';

class Persona {
    private $id;
    private $nombre;
    private $apellidos;
    private $email;

    function __construct($id=0, $nombre="", $apellidos="", $email="") {
        $this->id = $id;
        $this->nombre = $nombre;
        $this->apellidos = $apellidos;
        $this->email = $email;
    }

    public function getId()  {return $this->id; }
    public function getNombre() { return $this->nombre; }
    public function getApellidos() { return $this->apellidos; }
    public function getEmail() { return $this->email; }

    public function setId($id) { $this->id = $id; }
    public function setNombre($nombre) { $this->nombre = $nombre; }
    public function setApellidos($apellidos) { $this->apellidos = $apellidos; }
    public function setEmail($email) { $this->email = $email; }

    //Inserta el alumno en la BD
    public function insertar() {
        $conexion = escuelaDB::conexion();
        $insercion = $conexion->prepare("INSERT INTO alumno (nombre, apellidos, email) VALUES (?, ?, ?)");
        $insercion->execute([$this->nombre, $this->apellidos, $this->email]);
        $conexion = null;
    }
        // UPDATE
    public function update() {
        $conexion = escuelaDB::conexion();
        $actualiza = "UPDATE alumno SET nombre='$this->nombre', apellidos='$this->apellidos',
                      email='$this->email' WHERE id='$this->id'";
        $conexion->exec($actualiza);
        $conexion = null;
    }

    // SELECT de un alumno por su id (false si no existe)
    public static function selectById($id) {
        $conexion = escuelaDB::conexion();
        $seleccion = "SELECT id, nombre, apellidos, email FROM alumno WHERE id=$id";
        $consulta = $conexion->query($seleccion);
        if ($consulta->rowCount() > 0) {
            $registro = $consulta->fetchObject();
            $conexion = null;
            return new Persona($registro->id, $registro->nombre, $registro->apellidos, $registro->email);
        } else {
            $conexion = null;
            return false;
        }
    }

    //Borrar de la BD artículo
    public function delete() {
        $conexion = escuelaDB::conexion();
        $borrado = $conexion->prepare("DELETE FROM alumno WHERE id = ?");
        $borrado->execute([$this->id]);
        $conexion = null;
    }

    // Devuelve un array con todos los artículos
    public static function getAlumnos() {
        $conexion = escuelaDB::conexion();
        $seleccion = "SELECT id, nombre, apellidos, email FROM alumno ORDER BY apellidos DESC, id DESC";
        $consulta = $conexion->query($seleccion);
        $alumnos = [];
        while ($registro = $consulta->fetchObject()) {
            $alumnos[] = new Persona($registro->id, $registro->nombre, $registro->apellidos, $registro->email);
        }
        $conexion = null;
        return $alumnos;
    }
}
?>